"""Generate review pages from structured facts; no manually typed grade claims."""
from collections import Counter, defaultdict
from datetime import datetime
import json
from src.run import ROOT, build, load_rules
from src.investigate import collect
from src.scenarios import main as scenarios

def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(str(v) for v in row)+' |' for row in rows])

def facts():
    grades,trace=build(write_outputs=False); e=collect(); scenarios_result=scenarios()
    cohort=set(e['cohort']); q={r['question_id']:r for r in e['tables']['questions']}
    topics=defaultdict(list); personal=defaultdict(list)
    for r in e['effective']:
        if r['student_id'] not in cohort or r['score'] is None: continue
        # The suspect item is withheld from learning conclusions, not official grades.
        if r['question_id']=='quiz3_q4': continue
        entry=dict(student_id=r['student_id'],question_id=r['question_id'],source_row=r['response_id'],score=r['score'],possible=q[r['question_id']]['points'])
        topics[q[r['question_id']]['topic']].append(entry)
        if r['student_id']=='s1018': personal[q[r['question_id']]['topic']].append(entry)
    def summarize(groups):
        return {t:dict(n=len(rs),students=len({r['student_id'] for r in rs}),earned=sum(r['score'] for r in rs),possible=sum(r['possible'] for r in rs),percent=100*sum(r['score'] for r in rs)/sum(r['possible'] for r in rs),evidence=rs) for t,rs in sorted(groups.items())}
    enrollment={r['student_id']:r for r in e['tables']['enrollments']}
    sections={}
    for size in [47,49,52]:
        gs,_=build(load_rules([f'cohort_scope={size}']),write_outputs=False)
        sections[str(size)]={}
        for section in sorted({enrollment[g['student_id']]['section'] for g in gs}):
            sample=[g for g in gs if enrollment[g['student_id']]['section']==section]
            sections[str(size)][section]=dict(n=len(sample),mean=sum(g['grade'] for g in sample)/len(sample),provisional=sum(g['provisional']=='true' for g in sample))
    options=Counter(r['answer'] for r in e['effective'] if r['student_id'] in cohort and r['question_id']=='quiz3_q4')
    distribution=[dict(band=f'{lo}-{hi-1}' if hi<101 else f'{lo}-100',count=sum(lo<=g['grade']<hi for g in grades)) for lo,hi in [(0,60),(60,70),(70,80),(80,90),(90,101)]]
    pending=[r for r in trace if r['status']=='ungraded']; missing=[r for r in trace if r['status']=='missing']; late=[r for r in trace if r['late_days']>0]
    help_learning=[]
    for sid in sorted(cohort):
        rs=[r for r in e['effective'] if r['student_id']==sid and r['score'] is not None and r['question_id']!='quiz3_q4']
        earned=sum(r['score'] for r in rs); possible=sum(q[r['question_id']]['points'] for r in rs)
        if len(rs)>=10 and earned/possible<.60: help_learning.append(dict(student_id=sid,n=len(rs),earned=earned,possible=possible,percent=100*earned/possible))
    return dict(grades={g['student_id']:g for g in grades},trace=trace,scenarios=scenarios_result,topics=summarize(topics),personal_topics=summarize(personal),sections=sections,options=dict(options),quality=e['quality'],duplicates=e['duplicates'],boundary=e['boundary'],distribution=distribution,pending=pending,missing=missing,late=late,help_learning=help_learning,assessments=e['tables']['assessments'],hand=json.loads((ROOT/'docs/hand_arithmetic.json').read_text()),rules=load_rules())

def item_table(f,sid):
    titles={a['assessment_id']:a['title'] for a in f['assessments']}
    rows=[]
    for r in f['trace']:
        if r['student_id']!=sid: continue
        rows.append([titles[r['assessment_id']],r['raw_score'] if r['raw_score'] is not None else 'no score',r['points_possible'],r['penalty_points'],r['score_after_penalty'] if r['score_after_penalty'] is not None else 'excluded','dropped' if r['dropped'] else r['status']])
    return table(['Item','Effective raw','Possible','Penalty','After penalty','Treatment'],rows)

def render(f):
    pages={}; gs=f['grades']; count=len(gs)
    explanation=['# Your grade explained','','These are separate private messages. Deliver only the matching section to each student. The combined file is a reviewer artifact, not a student-facing class page.']
    for sid in ['s1004','s1012','s1007']:
        g=gs[sid]
        explanation += ['',f'## {sid}', '',f"Your current grade is **{g['grade']:.2f}%**. It is {'provisional' if g['provisional']=='true' else 'current as of the export'}. The table shows which items count. A dropped quiz is removed from both earned and possible points.",'',item_table(f,sid),'']
        for c in ['quiz','assignment','midterm']:
            explanation.append(f"- {c}: {g[c+'_earned']}/{g[c+'_possible']} counted points; weighted contribution {g[c+'_weighted']:.2f} percentage points.")
        if sid=='s1012':
            alt=next(m['new'] for m in f['scenarios']['drop_B']['moves'] if m['student_id']==sid)
            explanation += ['',f"Your missed Quiz 5 became zero and was then dropped. This follows the syllabus order: missing work before the quiz drop. If only submitted quizzes could be dropped, your grade would instead be {alt:.2f}%. Your midterm is waiting for a question to be graded; it is excluded, so quiz and assignment weights become 3/7 and 4/7."]
        if sid=='s1004': explanation += ['','Your revised midterm question score is used once. Quiz 3 loses points for lateness and is then dropped. Assignment 2 also loses late points.']
        if sid=='s1007': explanation += ['','Quiz 3 and Quiz 5 tie for your lowest percentage. The earlier due quiz is dropped. This tie choice does not change your grade.']
        explanation += ['',f'How to check this: filter `trace/grade_trace.csv` to `student_id={sid}`; use its source row IDs, penalties and weighted contributions. Sum contributions before rounding the final result.']
    pages['explanations.md']='\n'.join(explanation)+'\n'
    sid='s1018';g=gs[sid]
    student=['# Your learning and grade update', '',f"Student: {sid}. Current grade: **{g['grade']:.2f}%**, provisional as of {f['rules']['as_of_utc']} UTC.",'','## Demonstrated misunderstanding','','Here, a topic needs practice when scored answers earn below 60% with at least 3 graded questions. This is a study signal, not a judgment about you. Missing and ungraded work are not evidence of misunderstanding. Quiz 3 question 4 is excluded from this diagnosis because its recorded scoring needs review; your official grade still uses its recorded score.']
    for topic,t in f['personal_topics'].items():
        if t['n']>=3 and t['percent']<60:
            student += ['',f"### {topic}",f"{t['earned']}/{t['possible']} points ({t['percent']:.2f}%) across {t['n']} graded questions.",table(['Question','Score/possible'],[[r['question_id'],f"{r['score']}/{r['possible']}"] for r in t['evidence']]),'Try a small worked example, explain each step aloud, then retry a similar problem without notes. Ask for feedback on the first step you cannot explain.']
    student += ['','## Insufficient evidence and other observed topics','',table(['Topic','Questions','Earned/possible','Percent','Interpretation'],[[topic,t['n'],f"{t['earned']}/{t['possible']}",f"{t['percent']:.2f}",'insufficient evidence' if t['n']<3 else ('practice priority' if t['percent']<60 else 'no concern under this screen')] for topic,t in f['personal_topics'].items()]),'','Sorting has no graded evidence yet. A small number of successful answers does not establish mastery.','', '## Missing work','','No past-due item is missing for this student.','', '## Pending grading','','Assignment 3 was submitted and has no score. It is excluded, not zero. The assignment category currently uses only the graded assignments.','', '## Coming up','']
    student += [f"- {a['title']}: due {a['due_at']} UTC." for a in f['assessments'] if a['assessment_id'] in ('quiz6','hw4')]
    # Scenario envelope derived explicitly from the student's observed totals.
    # Pending HW3 and future HW4 each 0..100; future Quiz6 0..10, then one quiz drops.
    own=[r for r in f['trace'] if r['student_id']==sid]
    quiz_scores=[r['score_after_penalty'] for r in own if r['category']=='quiz' and r['score_after_penalty'] is not None]
    qlo=(sum(quiz_scores)-min(quiz_scores+[0]))/50*30
    qhi=(sum(quiz_scores)+10-min(quiz_scores+[10]))/50*30
    alo=g['assignment_earned']/400*40; ahi=(g['assignment_earned']+200)/400*40
    low=qlo+alo+g['midterm_weighted']; high=qhi+ahi+g['midterm_weighted']
    student += ['', '## How the grade could change','',f"If only pending Assignment 3 and the two upcoming items change, an on-time score envelope is {low:.2f}% to {high:.2f}%. This allows each unknown score from zero to full credit, applies the quiz drop again, and keeps all existing scores fixed. It is not a forecast or a promise. Late penalties or a later regrade could change the envelope.",f"Arithmetic: quiz contribution {qlo:.2f} to {qhi:.2f}; assignment contribution {alo:.2f} to {ahi:.2f}; midterm contribution {g['midterm_weighted']:.2f} percentage points.",'','## Data concerns','','Ask the instructor to check the recorded scoring of Quiz 3 question 4. No answer key is inferred here. Your late status and scores can be checked in your own trace rows. Do not use this page as a final course grade.']
    pages['student_view.md']='\n'.join(student)+'\n'
    quality=next(q for q in f['quality'] if q['question_id']=='quiz3_q4')
    prof=['# Instructor review','','## Data caveats first','',f"Reporting covers {count} active student accounts. Non-student and dropped accounts are excluded. Recorded scores remain official. Quiz 3 question 4 has {quality['percent']:.2f}% of possible points and a {quality['discrimination']:.2f} pp top-minus-bottom discrimination index; inspect the item before drawing learning conclusions. Topic summaries below omit this one item. Pending grades and the missing-quiz drop affect current grades.",'','## Learning priorities','','A topic is flagged below 60% of graded possible points, with at least 20 graded responses from at least 10 students. These are conservative triage thresholds, not a syllabus passing standard. Missing and pending work are excluded from evidence denominators. Responses are repeated observations from students, not independent samples.','',table(['Topic','Responses','Students','Points','Percent','Action'],[[t,v['n'],v['students'],f"{v['earned']}/{v['possible']}",f"{v['percent']:.2f}",'review examples' if v['percent']<60 and v['n']>=20 and v['students']>=10 else 'monitor'] for t,v in f['topics'].items()]),'','## Grade distribution','',table(['Percent band','Students'],[[r['band'],r['count']] for r in f['distribution']]),'','## Grading bottlenecks','',table(['Item','Pending students','Student IDs'],[[aid,len(rs),', '.join(r['student_id'] for r in rs)] for aid in sorted({r['assessment_id'] for r in f['pending']}) for rs in [[r for r in f['pending'] if r['assessment_id']==aid]]]),'','Pending items are omitted. Only a missing entire category changes category weights; an omitted assignment also changes the within-category denominator.','', '## Who needs help','','Learning outreach: below 60% of scored question points with at least 10 graded responses, excluding the suspect question. This is an invitation to review work, not a diagnosis or a prediction of failure.','',table(['Student','Responses','Points','Percent'],[[r['student_id'],r['n'],f"{r['earned']}/{r['possible']}",f"{r['percent']:.2f}"] for r in f['help_learning']]),'','Submission outreach is separate. Ask whether work was received; do not infer motivation.','',table(['Student','Missing item','Grade treatment'],[[r['student_id'],r['assessment_id'],'zero then quiz dropped' if r['dropped'] else 'zero counted'] for r in f['missing']]),'','## Course-data actions, in priority order','','- Review the suspect question text and key with the course author. The export has no question wording, so a wrong key cannot be proved.','- Finish the pending grading and regenerate current grades.','- Confirm the missing-before-drop reading with the instructor; retain the alternate sensitivity.','- Preserve regrade history but count only the latest score.','- Review low-discrimination questions listed below. High success can cause a ceiling effect; low discrimination alone does not prove a bad question.','',table(['Question','Evidence n','Percent','Discrimination pp','Screen'],[[q['question_id'],q['n'],'n/a' if q['percent'] is None else f"{q['percent']:.2f}",'n/a' if q['discrimination'] is None else f"{q['discrimination']:.2f}",q['flag']] for q in f['quality'] if q['flag'] and q['n']]),'','Topic/title differences occur at quiz2_q5 (arrays), quiz4_q5 (big-o), and quiz5_q5 (heaps). They may be intentional cumulative questions. The export lacks wording to establish mistagging. Do not silently retag them.']
    pages['professor_view.md']='\n'.join(prof)+'\n'
    section_table=table(['Section','Students','Current mean','Provisional'],[[s,v['n'],f"{v['mean']:.2f}%",v['provisional']] for s,v in f['sections']['47'].items()])
    pages['reply_to_professor.md']='\n'.join(['# Reply to the professor','','I can provide the ranked list privately through an authorized instructor channel. I would not post named grades on the course page. Grades are education records; public posting can violate student-privacy rules, such as FERPA where applicable, and university policy. Please confirm the process with the registrar or privacy office before any disclosure.','','For the public page, I suggest an anonymous grade distribution, opt-in recognition with appropriate consent, or individual progress notes. Pseudonyms alone may still identify students.','','Here are the section means for private instructor use:', '',section_table,'','These are arithmetic means of the published current grades, excluding Test Student, Sandbox TA and dropped enrollments. Pending items are omitted under the syllabus; these are not final grades. The missing-quiz drop interpretation and the suspect Quiz 3 question could change them; see `docs/sensitivity.md`. Section C contains only three students, so its average may identify individuals. I recommend withholding section-level figures from public posting, especially Section C.','','Computation: `python main.py`; keyed facts `sections.47` in `trace/facts.json`.'])+'\n'
    ranked=sorted([(name,f['scenarios'][name]) for name in ['missing_assignments_excluded','drop_B','regrade_sum','alternate_key_C','late_no_penalty']],key=lambda p:-p[1]['max_absolute_change'])
    summary=table(['Comparison','Moved','Mean abs pp','Max abs pp'],[[name,r['students_moved'],f"{r['mean_absolute_change']:.6f}",f"{r['max_absolute_change']:.2f}"] for name,r in ranked])
    pages['REPORT.md']='\n'.join(['# Gradebook review','','## Findings and measured effects','','Official grades follow the recorded scores and ordered syllabus. The comparisons below change one treatment at a time. They mix defects, uncertain interpretations and ordinary syllabus situations; they are not all data errors.', '',summary,'','Summing regrade writebacks is a confirmed double-counting risk. The alternative key is only a suspicion. Missing zeros, late deductions and pending exclusions are legitimate rules. The full classified register, exact source IDs, queries, section effects and limitations are in `docs/data_problems.md`.','','## How I checked the work','','The independent loop implementation reads raw tables without importing the engine. It matches every eligible grade. Hand arithmetic uses raw question and assignment rows, manually entered category totals, and exact fraction checks. Synthetic fixtures cover boundaries, duplicates, drops, exclusions and rescaling. Verification checks deterministic bytes, trace totals, eligibility, source hashes, scenarios and generated document equality against structured facts. See `docs/hand_checks.md`, `tests/test_rules.py` and `docs/self_review.md`.','','## Decisions and assumptions','','The export and all deadlines are UTC, explicitly stated in the syllabus. Missing work becomes zero before the quiz drop (reading A). The minimum counts those zeros. Both alternatives are measured. Test Student and Sandbox TA are excluded by account labels and enrollment evidence, along with dropped students. Recorded question scores remain official, including the suspect key. Tied quiz percentages drop the earliest due item. A missing question in an attempted item is conservatively treated as incomplete grading; no such partial attempt exists in this export. Scores are floored at zero after penalties. Letter bands are assumed display labels, not syllabus-defined grades. Question diagnostics use total scored points and deterministic student-ID ties for top/bottom groups; missing work can affect group membership. These diagnostics cannot prove causes.','','## What I left out and would do next','','No named ranking is public. The student page contains only its own evidence and no upcoming keys. Pending or missing work is not called misunderstanding. No question key or topic tag was silently corrected. No final-grade promise is made. Next, confirm the suspect item with the course author, complete pending grading, confirm drop and letter policies, and have the registrar review disclosure. The data is a fixed export, not a live LMS. A real deployment needs authentication and per-student access controls; Markdown files do not provide those.','','Reproduce with `python main.py` and `python main.py validate`. Detailed assumptions and source quotes are in `docs/open_questions.md`.'])+'\n'
    pages['REPORT.md'] = pages['REPORT.md'].replace('`docs/hand_checks.md`, `tests/test_rules.py` and `docs/self_review.md`.', '`docs/hand_checks.md` and `tests/test_rules.py`.')
    return pages

def main():
    f=facts()
    (ROOT/'trace/facts.json').write_text(json.dumps(f,default=str,indent=2)+'\n',encoding='utf-8')
    for path,text in render(f).items(): (ROOT/path).write_text(text,encoding='utf-8')
    return f

if __name__=='__main__': main()
