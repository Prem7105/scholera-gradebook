"""Invariant checks for generated grade files. Run with `python -m src.checks`."""
from __future__ import annotations
import csv
from collections import defaultdict
from pathlib import Path
from src.run import ROOT, build

def read(path):
    with open(path,newline="",encoding="utf-8") as f: return list(csv.DictReader(f))

def main():
    first, _ = build()
    grades=read(ROOT/"grades.csv"); trace=read(ROOT/"trace"/"grade_trace.csv")
    assert len(grades)==47, "47 active human accounts expected"
    assert len({r['student_id'] for r in grades})==len(grades), "one grade per student"
    assert all(0<=float(r['grade'])<=100 for r in grades), "grade bounds"
    by=defaultdict(list)
    for r in trace: by[r['student_id']].append(r)
    for g in grades:
        rows=by[g['student_id']]
        for category in ('quiz','assignment','midterm'):
            earned=sum(float(r['score_after_penalty']) for r in rows if r['category']==category and r['counted']=='True' and r['dropped']=='False')
            assert round(earned,2)==float(g[f'{category}_earned']), f"trace earned mismatch {g['student_id']} {category}"
    second,_=build()
    assert first==second, "non-deterministic grade rows"
    assert len(trace)==47*11, "every student must have every assessment in the trace"
    assert sum(r['status']=='not_yet_due_excluded' for r in trace)==47*2, "future items retained and excluded"
    print(f"SELF-CONSISTENCY PASS: 47 unique eligible students; {len(trace)} trace rows; trace reconciliation; bounds; deterministic rerun. Independent verification pending.")
if __name__=='__main__': main()
