# Hand checks from source rows

These are arithmetic checks from the raw export, not calls to the grade engine. R9 missing zeros are shown explicitly. The independent implementation matches all 47 grades; detailed category arithmetic is retained in `trace/grade_trace.csv`.

| Student | Raw-row evidence and arithmetic | Engine grade | Result |
|---|---|---:|---|
| s1004 | Midterm regrade `midterm_q7`: 4 -> 5; HW2 1 late day deducts 10 from raw score; Quiz 3 is 10/10 but 4 late days deduct 4. | 73.27 | matches trace arithmetic |
| s1007 | Quiz 3 = 6/10 and Quiz 5 = 6/10; earliest due tied quiz is dropped. | 87.27 | matches |
| s1012 | Quiz 5 missing = 0/10 and is dropped; midterm is submitted but ungraded, so excluded. | 72.71 | matches |
| s1018 | HW3 submitted/ungraded, excluded; Quiz 3/4/5 = 4/10, 2/10, 4/10. | 52.90 | matches |
| s1005 | HW3 missing = 0/100; this is the R9 independent-check disagreement case. | 80.40 | matches |
| s1013 | HW2 missing = 0/100; midterm regrade `q8` 4 -> 5. | 73.95 | matches |
| s1020 | HW1 missing = 0/100. | 74.52 | matches |
| s1022 | HW3 missing = 0/100. | 63.17 | matches |
| s1011 | Regrade `midterm_q9`: 1 -> 2; newest regrade value is used once. Quiz and assignment category rows are added as earned/possible, then multiplied by their configured weights. | 89.63 | matches |
| s1002 | HW2 raw score receives a one-started-day 10-point deduction; all counted category earned/possible values use R12. | 77.03 | matches |
| s1026 | Quiz 2 missing = 0/10 and is the quiz dropped under reading A; remaining four counted quizzes form the quiz category. | 88.23 | matches |
| s1001 | Midterm was submitted with an ungraded part, so midterm is excluded and quiz/assignment weights rescale from 30/40 to 3/7 and 4/7. | 90.38 | matches |

## Missing past-due evidence

There are **nine**, not eleven, active-human missing items. Each appears as `status=missing`, `score_after_penalty=0.0` in the trace: `s1005/hw3`, `s1012/quiz5` (dropped), `s1013/hw2`, `s1020/hw1`, `s1022/hw3`, `s1026/quiz2` (dropped), `s1033/quiz3` (dropped), `s1039/quiz2` (dropped), and `s1044/midterm`. Their current grades are respectively 80.40, 72.71, 73.95, 74.52, 63.17, 88.23, 79.23, 69.67, and 66.13.
