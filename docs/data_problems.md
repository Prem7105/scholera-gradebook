# Data problems and measured impact

## Ranked findings

| Rank | Problem | Evidence | Measured impact |
|---:|---|---|---|
| 1 | Missing-quiz drop interpretation is not explicit | `s1012/quiz5`, `s1026/quiz2`, `s1033/quiz3`, `s1039/quiz2`; syllabus lines 15 and 17 | Alternative submitted-only drop moves 4 students; mean 0.36 over 47; max 6.42. |
| 2 | Regrade writebacks create duplicate response pairs | `responses`: six duplicate `(student_id,question_id)` pairs match all six `regrades` rows | Impact measurement NOT DONE; summing rows is known to inflate six midterm question totals. |
| 3 | Possible incorrect key on `quiz3_q4` | `questions.answer_key=B`; 40/51 chose C and scored 0; 9 chose B and scored 2 | Alternate-key grade impact NOT DONE; item rate 17.4%, discrimination -31.3 pp. |
| 4 | Two non-student active accounts | `students`: `s9001/Test Student`, `s9002/Sandbox TA` | Cohort grade/section impact NOT DONE; excluded by documented assumption. |
| 5 | Pending grading | seven HW3 and five midterm submitted items have null score | Current grade is provisional for affected students; numeric future change depends on unknown scores. |

## Row-level evidence and queries

**Duplicate regrades:** `SELECT student_id, question_id, count(*) FROM responses GROUP BY 1,2 HAVING count(*) > 1;` and `SELECT * FROM regrades;`. The six response groups are `s1004/midterm_q7`, `s1011/midterm_q9`, `s1013/midterm_q8`, `s1028/midterm_q10`, `s1036/midterm_q8`, and `s1039/midterm_q7`.

**Missing items:** `WITH expected AS (...) SELECT ...` as recorded in `docs/phase0_addendum.md`; the nine eligible rows are listed in `docs/hand_checks.md`.

**Key concern:** `SELECT answer, score, count(*) FROM responses WHERE question_id='quiz3_q4' GROUP BY 1,2;` returns A/0/1, B/2/9, C/0/40, D/0/1.
