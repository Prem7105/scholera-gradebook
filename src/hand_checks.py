"""Render raw records beside manually entered category arithmetic; never call engine."""
import csv
import json
from fractions import Fraction
from src.investigate import ROOT, collect

def main():
    evidence=collect()
    hand=json.loads((ROOT/'docs/hand_arithmetic.json').read_text())
    with (ROOT/'grades.csv').open(newline='') as f: grades={g['student_id']:g for g in csv.DictReader(f)}
    lines=['# Hand arithmetic from raw records','','The category numerators, denominators and rounded hand results in `docs/hand_arithmetic.json` were entered after inspecting the source rows. This renderer checks that arithmetic using exact fractions; it does not import or call the engine. Raw question scores are shown below, including old and revised copies. Use the latest regrade once. Grades match at the published two-decimal precision, not at an invented infinite precision.','','Raw queries: `SELECT * FROM responses WHERE student_id = ? ORDER BY question_id, graded_at, response_id`; `SELECT * FROM regrades WHERE student_id = ? ORDER BY regraded_at`; `SELECT * FROM assignment_submissions WHERE student_id = ?`; `SELECT * FROM assessments ORDER BY due_at`. All connections are read-only.','','Rules: subtract 10% of possible points per started late day, capped at 50%; floor at zero (ASSUMED). Future Quiz 6 and HW4 are excluded for every student. Missing due work counts zero; a submitted item with any ungraded question is excluded. Drop the lowest counting quiz after penalties, tie by due date.','','A displayed raw sum below is evidence, not an engine subtotal. Manually entered category totals are checked separately.']
    weights={'quiz':Fraction(3,10),'assignment':Fraction(4,10),'midterm':Fraction(3,10)}
    assessments={a['assessment_id']:a for a in evidence['tables']['assessments']}
    questions={q['question_id']:q for q in evidence['tables']['questions']}
    matched=0
    for sid,h in hand.items():
        lines += ['',f'## {sid}','','| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |','|---|---|---:|---|---|']
        for aid,a in assessments.items():
            if a['category']=='assignment':
                rs=[r for r in evidence['tables']['assignment_submissions'] if r['student_id']==sid and r['assessment_id']==aid]
                raw='; '.join(f"{r['submission_id']}={r['score']}" for r in rs)
            else:
                rs=[r for r in evidence['tables']['responses'] if r['student_id']==sid and questions[r['question_id']]['assessment_id']==aid]
                raw='; '.join(f"{r['response_id']} ({r['question_id']})={r['score']}" for r in sorted(rs,key=lambda r:(r['question_id'],r['response_id'])))
            lines.append(f"| {aid} | {raw or 'no rows'} | {a['points_possible']} | {str(rs[0]['submitted_at']) if rs else 'none'} | {a['due_at']} |")
        rg=[r for r in evidence['tables']['regrades'] if r['student_id']==sid]
        lines += ['', 'Regrades: '+('; '.join(f"{r['regrade_id']} {r['question_id']}: {r['old_score']} -> {r['new_score']} at {r['regraded_at']}" for r in rg) or 'none')+'.']
        lines += ['',WORKINGS[sid], '', '| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |','|---|---|---:|---|---:|']
        denominator=sum(w for c,w in weights.items() if h[c][1])
        total=Fraction(0)
        for c,w in weights.items():
            n,d=h[c]; weight=w/denominator if d else Fraction(0); pct=Fraction(n,d)*100 if d else Fraction(0); term=pct*weight;total+=term
            lines.append(f'| {c} | {n}/{d} | {float(pct):.8f} | {weight} | {float(term):.8f} |')
            assert float(grades[sid][c+'_earned'])==n and float(grades[sid][c+'_possible'])==d,(sid,c,'manual category differs')
        calculated=round(float(total),2)
        assert calculated==h['hand_grade'],(sid,'manual result arithmetic',calculated,h['hand_grade'])
        diff=round(h['hand_grade']-float(grades[sid]['grade']),2)
        assert diff==0,(sid,diff)
        matched+=1
        lines += ['',f"Hand result: {h['hand_grade']:.2f}; engine: {float(grades[sid]['grade']):.2f}; difference: {diff:.2f} pp. Exact fraction before final rounding: {total}. Weight denominator: {denominator}."]
    lines += ['',f'Checked: {len(hand)} distinct students. Exact published-grade matches: {matched}. Differences: {len(hand)-matched}.']
    (ROOT/'docs/hand_checks.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    return dict(checked=len(hand),matched=matched,differences=len(hand)-matched)

WORKINGS={
's1004':'Quiz raw totals 8,8,10,8,8. Quiz 3 is four started days late: 10 - 4 = 6, dropped; 8+8+8+8=32/40. HW2 is one day late: 64-10=54; 69+54+80=203/300. Midterm latest question totals: 0+5+5+5+5+0+5+4+3+5=37/50. All categories count; no rescale.',
's1007':'Quizzes 10,8,6,8,6; drop Quiz 3 by earliest due tie: 10+8+8+6=32/40. Assignments 100+81+100=281/300. Midterm 5+5+5+5+5+0+5+4+5+4=43/50. No late deductions or rescale.',
's1012':'Quizzes 6,8,6,10,missing zero; drop Quiz 5: 6+8+6+10=30/40. Assignments 76+69+68=213/300. Midterm q9 has no score: whole midterm excluded. No penalties. Remaining weights 0.30+0.40=0.70, giving 3/7 and 4/7.',
's1018':'Quizzes 10,8,4,2,4; drop Quiz 4: 10+8+4+4=26/40. Assignments 70+52=122/200; HW3 pending excluded. Midterm 0+5+0+0+0+0+5+4+0+1=15/50. No penalties; all categories remain present, so no rescale.',
's1005':'Quizzes 10,10,8,10,10; drop Quiz 3: 40/40. Assignments 91+80+0=171/300 including missing HW3. Midterm 5+5+5+5+5+5+4+5+3+4=46/50. No penalties or rescale.',
's1013':'Quiz 1: 10-1=9 for one started late day. Quiz totals 9,10,8,10,4; drop Quiz 5: 9+10+8+10=37/40. Assignments 84+0=84/200: HW2 missing zero, HW3 pending excluded. Midterm 5+5+5+5+5+5+5+5+5+4=49/50 after q8 regrade. No category rescale.',
's1020':'Quiz 4: 10-1=9 for one started late day. Quiz totals 10,8,8,9,8; earliest tied lowest Quiz 2 drops: 10+8+9+8=35/40. Assignments missing HW1 zero+100+100=200/300. Midterm 5+5+5+5+0+0+5+5+3+3=36/50. No rescale.',
's1022':'Quiz totals 10,8,4,8,4; drop Quiz 3: 10+8+8+4=30/40. HW2 is one started day late: 64-10=54; HW3 missing: 71+54+0=125/300. Midterm 5+5+5+0+5+5+3+4+4+4=40/50. No rescale.',
's1011':'Quiz totals 10,8,8,8,6; drop Quiz 5: 34/40. Assignments 92+100+91=283/300. Midterm 5+5+5+5+5+5+4+3+2+5=44/50 after q9 regrade. No penalties or rescale.',
's1002':'Quiz totals 10,6,6,10,8; drop Quiz 2 by earliest due tie: 10+6+10+8=34/40. HW2 is one started day late: 82-10=72; 89+72+86=247/300. Midterm 5+5+5+0+0+5+3+4+1+3=31/50. No rescale.',
's1026':'Quizzes 10,missing zero,8,10,6; drop missing Quiz 2: 10+8+10+6=34/40. Assignments 94+83+82=259/300. Midterm 5+5+5+5+5+5+5+4+3+5=47/50. No penalties or rescale.',
's1001':'Quiz totals 10,10,8,8,6; drop Quiz 5: 36/40. Assignments 85+96+91=272/300. Midterm q9 ungraded: exclude whole midterm. No penalties. Weights become 3/7 and 4/7.'}

if __name__=='__main__': main()
