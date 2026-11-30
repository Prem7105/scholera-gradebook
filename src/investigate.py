"""Read-only source evidence and question-level statistics, independent of grades."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import duckdb

ROOT=Path(__file__).resolve().parents[1]

def collect():
    with duckdb.connect(str(ROOT/'data/gradebook.duckdb'),read_only=True) as db:
        tables={}
        for (name,) in db.execute('SHOW TABLES').fetchall():
            cur=db.execute('SELECT * FROM '+name)
            tables[name]=[dict(zip([c[0] for c in cur.description],r)) for r in cur.fetchall()]
    active={e['student_id'] for e in tables['enrollments'] if e['status']=='active'}
    nonstudents={s['student_id'] for s in tables['students'] if s['name'] in ('Test Student','Sandbox TA')}
    cohort=active-nonstudents
    latest={}
    for r in sorted(tables['regrades'],key=lambda r:(r['regraded_at'],r['regrade_id'])): latest[r['student_id'],r['question_id']]=r
    grouped=defaultdict(list)
    for r in tables['responses']: grouped[r['student_id'],r['question_id']].append(r)
    effective=[]
    for key,rs in sorted(grouped.items()):
        row=max(rs,key=lambda r:(str(r['graded_at'] or ''),r['response_id'])).copy()
        if key in latest: row['score']=latest[key]['new_score']
        effective.append(row)
    questions={q['question_id']:q for q in tables['questions']}
    totals=defaultdict(float)
    for r in effective:
        if r['student_id'] in cohort and r['score'] is not None: totals[r['student_id']]+=r['score']
    ordered=sorted(cohort,key=lambda s:(-totals[s],s))
    third=(len(ordered)+2)//3
    top=set(ordered[:third]); bottom=set(ordered[-third:])
    quality=[]
    for qid,q in sorted(questions.items()):
        rs=[r for r in effective if r['question_id']==qid and r['student_id'] in cohort and r['score'] is not None]
        rate=lambda group: sum(r['score']/q['points'] for r in group)/len(group)*100 if group else None
        high=rate([r for r in rs if r['student_id'] in top]); low=rate([r for r in rs if r['student_id'] in bottom])
        pct=rate(rs); disc=high-low if high is not None and low is not None else None
        flag='no graded evidence' if not rs else ('review' if pct<30 or disc<0 else ('monitor' if disc<15 else ''))
        quality.append(dict(question_id=qid,topic=q['topic'],n=len(rs),percent=pct,discrimination=disc,flag=flag))
    duplicates=[]
    for key,rs in grouped.items():
        if len(rs)>1:
            rg=latest.get(key)
            duplicates.append(dict(student_id=key[0],question_id=key[1],response_ids=[r['response_id'] for r in rs],scores=[r['score'] for r in rs],regrade=rg))
    assessments={a['assessment_id']:a for a in tables['assessments']}
    boundary=[]
    for table,idcol in [('responses','response_id'),('assignment_submissions','submission_id')]:
        for r in tables[table]:
            aid=r.get('assessment_id') or questions[r['question_id']]['assessment_id']
            due=assessments[aid]['due_at']; seconds=(r['submitted_at']-due).total_seconds()
            if seconds>=-60 and abs(seconds-round(seconds/86400)*86400)<=60:
                boundary.append(dict(table=table,row_id=r[idcol],student_id=r['student_id'],assessment_id=aid,seconds=seconds))
    return dict(tables=tables,cohort=sorted(cohort),effective=effective,quality=quality,duplicates=duplicates,boundary=boundary,nonstudents=sorted(nonstudents))

def main():
    evidence=collect()
    (ROOT/'trace/source_evidence.json').write_text(json.dumps(evidence,default=str,indent=2)+'\n',encoding='utf-8')
    with (ROOT/'trace/question_quality.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(evidence['quality'][0]));w.writeheader();w.writerows(evidence['quality'])
    return evidence

if __name__=='__main__': main()
