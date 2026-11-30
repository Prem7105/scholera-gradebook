"""One-command verification; failures propagate with a nonzero exit code."""
import json
import subprocess
import sys
from collections import Counter
from src.run import ROOT,build

def main():
    from tools.source_integrity import verify
    from src.independent_check import main as independent
    from src.hand_checks import main as hand
    from src.reports import facts
    from tools.audit_numbers import audit
    verify()
    paths=[ROOT/'grades.csv',ROOT/'trace/grade_trace.csv']
    before=[p.read_bytes() for p in paths]
    grades,trace=build()
    assert before==[p.read_bytes() for p in paths],'Official baseline was stale'
    build()
    assert before==[p.read_bytes() for p in paths],'Nondeterministic CSV bytes'
    assert len(grades)==47 and len({g['student_id'] for g in grades})==47
    assert set(Counter(r['student_id'] for r in trace).values())=={11}
    assert sum(r['status']=='not_yet_due_excluded' for r in trace)==94
    for g in grades:
        assert 0<=g['grade']<=100
        rs=[r for r in trace if r['student_id']==g['student_id']]
        assert round(sum(r['weighted_contribution'] for r in rs),2)==g['grade']
        weights=[float(pair.split('=')[1]) for pair in g['weights_used'].split(';')]
        assert abs(sum(weights)-1)<.000002
        for c in ('quiz','assignment','midterm'):
            used=[r for r in rs if r['category']==c and r['counted'] and not r['dropped']]
            assert round(sum(r['score_after_penalty'] for r in used),2)==g[c+'_earned']
            assert sum(r['points_possible'] for r in used)==g[c+'_possible']
    print('INVARIANTS PASS: 47 eligible grades; 517 item rows; trace reconciliation; weights; bounds; deterministic bytes.')
    independent()
    print('HAND CHECKS:',hand())
    saved=json.loads((ROOT/'trace/facts.json').read_text(encoding='utf-8'))
    actual=json.loads(json.dumps(facts(),default=str))
    assert saved==actual,'Facts differ from current source/config: regenerate'
    assert before==[p.read_bytes() for p in paths],'Scenarios modified official files'
    audit(actual)
    subprocess.run([sys.executable,'-m','pytest','-q','tests'],cwd=ROOT,check=True)
    print('VERIFY PASS: source, independent, hand, scenarios, facts, contextual documents and synthetic tests.')

if __name__=='__main__': main()
