"""Create grades.csv and output/grade_trace.csv from the read-only export."""
from __future__ import annotations
import csv, math, os
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import duckdb, yaml

ROOT = Path(__file__).resolve().parents[1]

def load_rules():
    with open(ROOT / "config" / "rules.yaml", encoding="utf-8") as f: return yaml.safe_load(f)

def letter(grade, cutoffs):
    return next(name for name, cutoff in cutoffs.items() if grade >= cutoff)

def build():
    rules = load_rules(); cutoff = datetime.fromisoformat(rules["as_of_utc"])
    con = duckdb.connect(str(ROOT / "data" / "gradebook.duckdb"), read_only=True)
    rows = lambda sql: con.execute(sql).fetchall()
    excluded = set(rules["excluded_student_ids"])
    students = [r[0] for r in rows("SELECT student_id FROM enrollments WHERE status='active' ORDER BY student_id") if r[0] not in excluded]
    assessments = {r[0]: {"title":r[1],"category":r[2],"due":r[3],"possible":float(r[4])} for r in rows("SELECT assessment_id,title,category,due_at,points_possible FROM assessments")}
    questions = defaultdict(list)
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
        assignments[(sid,aid)] = (rid,submitted,None if score is None else float(score),graded)

    trace=[]
    for sid in students:
        for aid,a in sorted(assessments.items(), key=lambda x:(x[1]["due"],x[0])):
            future=a["due"] > cutoff
            source=[]; submitted=None; raw=None; status="not_yet_due_excluded" if future else "missing"; flag=[]
            if a["category"] in ("quiz","midterm"):
                found=[]
                for qid,_ in questions[aid]:
                    rs=response.get((sid,qid),[]); source += [x[0] for x in rs]
                    if rs: found.append((qid,rs))
                if found:
                    submitted=min(x[1] for _,rs in found for x in rs)
                    if len(found) != len(questions[aid]) or any(all(x[2] is None for x in rs) for _,rs in found): status="ungraded"
                    else:
                        raw=0.0
                        for qid,rs in found:
                            raw += regrades.get((sid,qid),(max(rs,key=lambda x:x[3] or datetime.min)[2],None,None))[0]
                        status="counted"
                    if any(len(rs)>1 for _,rs in found): flag.append("duplicate_regrade_response")
            else:
                sub=assignments.get((sid,aid))
                if sub:
                    source=[sub[0]]; submitted=sub[1]; raw=sub[2]; status="ungraded" if raw is None else "counted"
            days=0; penalty=0.0
            if status=="counted" and submitted > a["due"]:
                days=math.ceil((submitted-a["due"]).total_seconds()/86400)
                penalty=min(days*rules["late_penalty_per_started_day"],rules["late_penalty_cap"])*a["possible"]
            if status=="counted": final=max(0.0,raw-penalty)
            else: final=0.0 if status=="missing" else None
            if status=="missing" and not future: flag.append("missing_past_due")
            if status=="ungraded": flag.append("awaiting_grading")
            if days: flag.append("late")
            trace.append({"student_id":sid,"assessment_id":aid,"category":a["category"],"source_row_ids":";".join(source),"submitted_at":submitted.isoformat(sep=" ") if submitted else "","due_at":a["due"].isoformat(sep=" "),"raw_score":raw,"points_possible":a["possible"],"status":status,"late_days":days,"penalty_points":penalty,"score_after_penalty":final,"dropped":False,"counted":status in ("counted","missing"),"weighted_contribution":0.0,"data_flags":";".join(flag)})
    by_student=defaultdict(list)
    for row in trace: by_student[row["student_id"]].append(row)
    grades=[]
    for sid in students:
        categories={}; flags=set()
        for category in rules["category_weights"]:
            items=[r for r in by_student[sid] if r["category"]==category and r["counted"]]
            if category=="quiz" and len(items)>=rules["minimum_quizzes_for_drop"]:
                for r in sorted(items,key=lambda x:(x["score_after_penalty"]/x["points_possible"],x["due_at"],x["assessment_id"]))[:rules["drop_lowest_quizzes"]]: r["dropped"]=True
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
        if sid in rules["missing_quiz_drop_sensitivity_students"]: flags.add("missing_quiz_drop_assumption")
        out={"student_id":sid,"grade":round(total*100,2),"letter":letter(total*100,rules["letter_cutoffs"]),"weights_used":";".join(f"{c}={categories[c]['weight']:.6f}" for c in categories),"provisional":str(provisional).lower(),"data_flags":";".join(sorted(flags))}
        for c,v in categories.items():
            out.update({f"{c}_earned":round(v["earned"],2),f"{c}_possible":round(v["possible"],2),f"{c}_weighted":round(v["pct"]*v["weight"]*100,2),f"{c}_used":v["used"],f"{c}_dropped":v["dropped"],f"{c}_missing":v["missing"],f"{c}_excused":0,f"{c}_late":v["late"],f"{c}_penalty_points":round(v["penalty"],2)})
        grades.append(out)
    os.makedirs(ROOT / "trace",exist_ok=True)
    def write(path, data):
        with open(path,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    write(ROOT / "grades.csv",grades); write(ROOT / "trace" / "grade_trace.csv",trace)
    return grades,trace
if __name__ == "__main__":
    grades,trace=build(); print(f"Wrote {len(grades)} grades and {len(trace)} trace rows.")
