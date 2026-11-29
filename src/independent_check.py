"""Independent loop-based grade calculation; deliberately does not import src.run."""
import csv, math
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import duckdb, yaml

ROOT=Path(__file__).resolve().parents[1]
def main():
    rules=yaml.safe_load(open(ROOT/'config/rules.yaml')); cut=datetime.fromisoformat(rules['as_of_utc'])
    db=duckdb.connect(str(ROOT/'data'/'gradebook.duckdb'),read_only=True); q=lambda s:db.execute(s).fetchall()
    cohort=[x[0] for x in q("select student_id from enrollments where status='active'") if x[0] not in set(rules['excluded_student_ids'])]
    A={x[0]:x[1:] for x in q('select assessment_id,category,due_at,points_possible from assessments')}
    Q=defaultdict(list)
    for x in q('select question_id,assessment_id,points from questions'): Q[x[1]].append((x[0],x[2]))
    latest={}
    for sid,qid,new,at in q('select student_id,question_id,new_score,regraded_at from regrades order by regraded_at desc'):
        latest.setdefault((sid,qid),new)
    R=defaultdict(list)
    for sid,qid,at,score,graded in q('select student_id,question_id,submitted_at,score,graded_at from responses'): R[sid,qid].append((at,score,graded))
    S={(sid,aid):(at,score,graded) for sid,aid,at,score,graded in q('select student_id,assessment_id,submitted_at,score,graded_at from assignment_submissions')}
    actual={}
    for sid in cohort:
        cat=defaultdict(list)
        for aid,(kind,due,maxp) in A.items():
            if due>cut: continue
            if kind in ('quiz','midterm'):
                parts=[R.get((sid,qid),[]) for qid,_ in Q[aid]]
                if not any(parts): value=0; keep=True
                elif any(not p or p[0][1] is None for p in parts): keep=False
                else:
                    submitted=min(z[0] for p in parts for z in p); value=sum(latest.get((sid,qid),p[0][1]) for (qid,_),p in zip(Q[aid],parts)); value-=min(math.ceil(max(0,(submitted-due).total_seconds())/86400)*rules['late_penalty_per_started_day'],rules['late_penalty_cap'])*maxp; keep=True
            else:
                sub=S.get((sid,aid)); keep=sub is None or sub[1] is not None; value=0 if sub is None else (sub[1] or 0)
                if sub is not None and keep and sub[0]>due: value-=min(math.ceil((sub[0]-due).total_seconds()/86400)*rules['late_penalty_per_started_day'],rules['late_penalty_cap'])*maxp
            if keep: cat[kind].append([aid,value,maxp,due])
        quiz=cat['quiz']
        if len(quiz)>=rules['minimum_quizzes_for_drop']: quiz.pop(min(range(len(quiz)),key=lambda i:(quiz[i][1]/quiz[i][2],quiz[i][3],quiz[i][0])))
        raw={k:(sum(x[1] for x in v),sum(x[2] for x in v)) for k,v in cat.items()}; present=[k for k,v in raw.items() if v[1]]; denom=sum(rules['category_weights'][k] for k in present)
        actual[sid]=round(sum(raw[k][0]/raw[k][1]*rules['category_weights'][k]/denom for k in present)*100,2)
    with open(ROOT/'grades.csv',newline='') as f: expected={r['student_id']:float(r['grade']) for r in csv.DictReader(f)}
    bad={s:(expected[s],actual[s]) for s in expected if expected[s]!=actual[s]}
    assert not bad, f'independent disagreements: {bad}'
    print(f'INDEPENDENT MATCH: {len(actual)} grades match.')
if __name__=='__main__': main()
