"""Create grades.csv and trace/grade_trace.csv from the read-only export."""
from __future__ import annotations
import csv, math, os, tempfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import duckdb, yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_CATEGORIES = {"quiz", "assignment", "midterm"}

def validate_rules(rules):
    """Reject a configuration that the syllabus engine cannot interpret safely."""
    if not isinstance(rules, dict):
        raise ValueError("Rules must be a mapping")
    required = {"as_of_utc", "category_weights", "late_penalty_per_started_day",
                "late_penalty_cap", "drop_lowest_quizzes",
                "minimum_quizzes_for_drop", "excluded_student_ids",
                "regrade_handling", "late_rounding", "deadline_offset_hours",
                "export_offset_hours", "quiz3_q4_key", "cohort_scope",
                "drop_reading", "zero_counts_for_minimum",
                "missing_assignment_handling", "letter_cutoffs"}
    missing = sorted(required - rules.keys())
    if missing:
        raise ValueError(f"Missing rule keys: {', '.join(missing)}")
    try:
        datetime.fromisoformat(str(rules["as_of_utc"]))
    except ValueError as exc:
        raise ValueError("as_of_utc must be an ISO datetime") from exc
    weights = rules["category_weights"]
    if set(weights) != REQUIRED_CATEGORIES:
        raise ValueError("category_weights must contain exactly assignment, midterm, quiz")
    if any(not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0 for v in weights.values()):
        raise ValueError("category_weights must be finite nonnegative numbers")
    if not math.isclose(sum(weights.values()), 1.0, abs_tol=1e-9):
        raise ValueError("category_weights must sum to 1")
    for name in ("late_penalty_per_started_day", "late_penalty_cap"):
        value = rules[name]
        if not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"{name} must be a finite fraction from 0 to 1")
    for name in ("drop_lowest_quizzes", "minimum_quizzes_for_drop"):
        if not isinstance(rules[name], int) or rules[name] < 0:
            raise ValueError(f"{name} must be a nonnegative integer")
    if rules["cohort_scope"] not in (47, 49, 52):
        raise ValueError("cohort_scope must be 47, 49, or 52")
    allowed = {"regrade_handling": {"latest", "sum_all"},
               "late_rounding": {"ceiling", "floor", "fractional"},
               "quiz3_q4_key": {"recorded", "alternate"},
               "drop_reading": {"A", "B"},
               "missing_assignment_handling": {"zero", "excluded"}}
    for name, values in allowed.items():
        if rules[name] not in values:
            raise ValueError(f"{name} must be one of {', '.join(sorted(values))}")
    return rules

def load_rules(overrides=()):
    """Load the syllabus configuration, applying explicit dotted-key overrides."""
    with open(ROOT / "config" / "rules.yaml", encoding="utf-8") as f:
        rules = yaml.safe_load(f)
    for override in overrides:
        if "=" not in override:
            raise ValueError(f"Rule override must be key=value: {override}")
        key, value = override.split("=", 1)
        target = rules
        parts = key.split(".")
        for part in parts[:-1]:
            target = target[part]
        if parts[-1] not in target:
            raise ValueError(f"Unknown rule: {key}")
        target[parts[-1]] = yaml.safe_load(value)
    return validate_rules(rules)

def letter(grade, cutoffs):
    return next(name for name, cutoff in cutoffs.items() if grade >= cutoff)

def build(rules=None, out=None, write_outputs=True, database=None, write_trace=True):
    output_path = out
    rules = rules or load_rules(); cutoff = datetime.fromisoformat(rules["as_of_utc"]) + timedelta(hours=rules["export_offset_hours"])
    con = duckdb.connect(str(database or ROOT / "data" / "gradebook.duckdb"), read_only=True)
    rows = lambda sql: con.execute(sql).fetchall()
    excluded = set(rules["excluded_student_ids"])
    enrollment = rows("SELECT student_id,status FROM enrollments ORDER BY student_id")
    students = [sid for sid,status in enrollment if rules["cohort_scope"] == 52 or (status == 'active' and (rules["cohort_scope"] == 49 or sid not in excluded))]
    assessments = {r[0]: {"title":r[1],"category":r[2],"due":r[3],"possible":float(r[4])} for r in rows("SELECT assessment_id,title,category,due_at,points_possible FROM assessments")}
    questions = defaultdict(list)
    for a in assessments.values():
        a['due'] += timedelta(hours=rules['deadline_offset_hours'])
    answers = {(sid,qid,rid):answer for sid,qid,rid,answer in rows("SELECT student_id,question_id,response_id,answer FROM responses")}
    for qid, aid, points in rows("SELECT question_id,assessment_id,points FROM questions"):
        questions[aid].append((qid, float(points)))
    regrades = {}
    for sid,qid,new,when,rid in rows("SELECT student_id,question_id,new_score,regraded_at,regrade_id FROM regrades ORDER BY regraded_at DESC,regrade_id DESC"):
        regrades.setdefault((sid,qid), (float(new),when,rid))
    response = defaultdict(list)
    for rid,sid,qid,submitted,score,graded in rows("SELECT response_id,student_id,question_id,submitted_at,score,graded_at FROM responses"):
        response[(sid,qid)].append((rid,submitted,None if score is None else float(score),graded))
    assignments = {}
    for rid,sid,aid,submitted,score,graded in rows("SELECT submission_id,student_id,assessment_id,submitted_at,score,graded_at FROM assignment_submissions"):
        if (sid,aid) in assignments: raise ValueError(f'Multiple assignment submissions: {sid}/{aid}')
        assignments[(sid,aid)] = (rid,submitted,None if score is None else float(score),graded)

    trace=[]
    for sid in students:
        for aid,a in sorted(assessments.items(), key=lambda x:(x[1]["due"],x[0])):
            future=a["due"] > cutoff
            source=[]; regrade_ids=[]; original=None; submitted=None; raw=None; status="not_yet_due_excluded" if future else "missing"; flag=[]
            if a["category"] in ("quiz","midterm"):
                found=[]
                for qid,_ in questions[aid]:
                    rs=response.get((sid,qid),[]); source += [x[0] for x in rs]
                    if rs: found.append((qid,rs))
                if found:
                    submitted=min(x[1] for _,rs in found for x in rs)
                    if len(found) != len(questions[aid]) or any(all(x[2] is None for x in rs) for _,rs in found): status="ungraded"
                    else:
                        raw=0.0; original=0.0
                        for qid,rs in found:
                            original += min(rs,key=lambda x:(x[3] or datetime.min,x[0]))[2]
                            chosen = max(rs,key=lambda x:(x[3] or datetime.min,x[0]))
                            value = regrades.get((sid,qid),(chosen[2],None,None))[0]
                            if (sid,qid) in regrades: regrade_ids.append(regrades[sid,qid][2])
                            if rules['regrade_handling'] == 'sum_all': value = sum(x[2] for x in rs)
                            if qid == 'quiz3_q4' and rules['quiz3_q4_key'] == 'alternate':
                                value = dict(questions[aid])[qid] if answers[sid,qid,chosen[0]] == 'C' else 0.0
                            raw += value
                        status="counted"
                    if any(len(rs)>1 for _,rs in found): flag.append("duplicate_regrade_response")
                    for qid,rs in found:
                        if len(rs)>1 and (sid,qid) not in regrades:
                            raise ValueError(f'Unresolved duplicate responses: {sid}/{qid}')
            else:
                sub=assignments.get((sid,aid))
                if sub:
                    source=[sub[0]]; submitted=sub[1]; raw=sub[2]; original=raw; status="ungraded" if raw is None else "counted"
            if future: status='not_yet_due_excluded'
            if status == 'missing' and a['category'] == 'assignment' and rules['missing_assignment_handling'] == 'excluded': status='missing_excluded'
            days=0; penalty=0.0
            if submitted and submitted > a["due"]:
                days=math.ceil((submitted-a["due"]).total_seconds()/86400)
                elapsed=(submitted-a['due']).total_seconds()/86400
                if rules['late_rounding'] == 'floor': days=math.floor(elapsed)
                elif rules['late_rounding'] == 'fractional': days=elapsed
                penalty=min(days*rules["late_penalty_per_started_day"],rules["late_penalty_cap"])*a["possible"]
            if status=="counted": final=max(0.0,raw-penalty)
            else: final=0.0 if status=="missing" else None
            if status=="missing" and not future: flag.append("missing_past_due")
            if status=="ungraded": flag.append("awaiting_grading")
            if days: flag.append("late")
            trace.append({"student_id":sid,"assessment_id":aid,"category":a["category"],"source_row_ids":";".join(source),"submitted_at":submitted.isoformat(sep=" ") if submitted else "","due_at":a["due"].isoformat(sep=" "),"raw_score":raw,"points_possible":a["possible"],"status":status,"late_days":days,"penalty_points":penalty,"score_after_penalty":final,"dropped":False,"counted":status in ("counted","missing"),"weighted_contribution":0.0,"data_flags":";".join(flag)})
            trace[-1].update(original_score=original,effective_score=raw,regrade_ids=';'.join(regrade_ids),exclusion_reason='' if status in ('counted','missing') else status,dropped_quiz_reason='')
    con.close()
    by_student=defaultdict(list)
    for row in trace: by_student[row["student_id"]].append(row)
    grades=[]
    for sid in students:
        categories={}; flags={f for r in by_student[sid] for f in r['data_flags'].split(';') if f}
        for category in rules["category_weights"]:
            items=[r for r in by_student[sid] if r["category"]==category and r["counted"]]
            eligible=[r for r in items if rules['drop_reading']=='A' or r['status']!='missing']
            minimum_items=[r for r in items if rules['zero_counts_for_minimum'] or r['score_after_penalty'] != 0]
            if category=="quiz" and len(minimum_items)>=rules["minimum_quizzes_for_drop"]:
                for r in sorted(eligible,key=lambda x:(x["score_after_penalty"]/x["points_possible"],x["due_at"],x["assessment_id"]))[:min(rules["drop_lowest_quizzes"], max(0,len(items)-1))]:
                    r["dropped"]=True
                    r['dropped_quiz_reason']='R11 lowest post-penalty percentage; ties by due date then ID'
            used=[r for r in items if not r["dropped"]]
            for r in items: flags.update(filter(None,r["data_flags"].split(";")))
            categories[category]={"earned":sum(r["score_after_penalty"] for r in used),"possible":sum(r["points_possible"] for r in used),"used":len(used),"dropped":sum(r["dropped"] for r in items),"missing":sum(r["status"]=="missing" for r in items),"late":sum(r["late_days"]>0 for r in items),"penalty":sum(r["penalty_points"] for r in items)}
        present=[c for c,v in categories.items() if v["possible"]>0]; base=sum(rules["category_weights"][c] for c in present)
        total=0.0
        for c,v in categories.items():
            pct=(v["earned"]/v["possible"] if v["possible"] else 0.0); weight=(rules["category_weights"][c]/base if c in present else 0.0); v["weight"]=weight; v["pct"]=pct; total += pct*weight
            for r in by_student[sid]:
                if r["category"]==c and r["counted"] and not r["dropped"] and v["possible"]: r["weighted_contribution"] = r["score_after_penalty"]/v["possible"]*weight*100
        pending=any(r["status"]=="ungraded" for r in by_student[sid]); provisional=pending or base<1
        if any(r['dropped'] and r['status']=='missing' for r in by_student[sid]): flags.add("missing_quiz_drop_assumption")
        out={"student_id":sid,"grade":round(total*100,2),"letter":letter(total*100,rules["letter_cutoffs"]),"weights_used":";".join(f"{c}={categories[c]['weight']:.6f}" for c in categories),"provisional":str(provisional).lower(),"data_flags":";".join(sorted(flags))}
        if not base:
            out['grade']=None; out['letter']=''; out['data_flags']='undefined_no_counted_categories'
        for c,v in categories.items():
            out.update({f"{c}_earned":round(v["earned"],2),f"{c}_possible":round(v["possible"],2),f"{c}_weighted":round(v["pct"]*v["weight"]*100,2),f"{c}_used":v["used"],f"{c}_dropped":v["dropped"],f"{c}_missing":v["missing"],f"{c}_excused":0,f"{c}_late":v["late"],f"{c}_penalty_points":round(v["penalty"],2)})
        grades.append(out)
    os.makedirs(ROOT / "trace",exist_ok=True)
    def write(path, data):
        """Write one generated CSV atomically in its destination directory."""
        path = Path(path)
        tmp_name = None
        try:
            with tempfile.NamedTemporaryFile("w", newline="", encoding="utf-8",
                                             dir=path.parent, delete=False) as f:
                tmp_name = f.name
                w=csv.DictWriter(f,fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
            os.replace(tmp_name, path)
        finally:
            if tmp_name and Path(tmp_name).exists():
                Path(tmp_name).unlink()
    if write_outputs:
        path = Path(output_path) if output_path else ROOT / 'grades.csv'
        path.parent.mkdir(parents=True,exist_ok=True)
        write(path,grades)
        if write_trace:
            write(path.with_name(path.stem+'_trace.csv') if output_path else ROOT / 'trace' / 'grade_trace.csv',trace)
    return grades,trace
if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--set',action='append',default=[])
    parser.add_argument('--out')
    args=parser.parse_args()
    if args.set and not args.out: parser.error('Overrides require --out to protect official outputs')
    grades,trace=build(load_rules(args.set),args.out); print(f"Wrote {len(grades)} grades and {len(trace)} trace rows.")
