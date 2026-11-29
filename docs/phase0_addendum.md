# Phase 0 addendum

All database work in this document used `duckdb.connect("data/gradebook.duckdb", read_only=True)`.
The comparison source was the repository at commit `a515d4e`.

## A. Assignment brief check

The PDF attachment was fetched and read. Its three pages match `README.md` in substance and in every required deliverable, filename, demo segment, time limit, submission address, and email-subject pattern. The PDF adds only presentational material: page headers, the title "SCHOLERA - TAKE-HOME ASSIGNMENT", and the sentence that the repository includes the brief as its README. It adds no requirement or deliverable absent from the README.

`docs/syllabus_rules.md` is the rule-by-rule transcription. It distinguishes source rules from assumptions.

## B1. Export timestamp and time handling

The timestamp is explicit syllabus text, not an inference: "All times are in UTC. Grades are calculated as of the export time: **2026-11-20 12:00 UTC**." `SCHEMA.md` also says all table times are UTC. No data table stores a separate export timestamp.

The late penalty depends only on the UTC difference between `submitted_at` and `due_at`; converting both instants to another timezone changes no penalty. Changing the **as-of instant** does not change a penalty on an existing submission. It can only change whether an unsubmitted item is past due or whether a future item belongs in the current view. At the stated instant, Quiz 6 is due 2026-11-27 23:59 UTC and HW4 is due 2026-12-04 23:59 UTC, so a small timezone representation change cannot alter current inclusion.

## B2. Late rule

R6 applies to "each item" after R4 explicitly defines quiz and midterm items; therefore it applies to quizzes, assignments, and the midterm. Six quiz items and thirteen assignments are late: 19 student-item penalties in all.

No late submission is within one minute of a 24-hour boundary after its due time. Therefore there is no boundary case whose current amount is unstable. Under the syllabus reading, every positive delay uses `ceil(delay / 24 hours)`. A completed-day reading would use `floor`, reduce every one of the 19 penalties by one day, and contradict "Any part of a day counts as a full day."

The largest observed cases are `s1004` Quiz 3 (4 started days), `s1008` HW2 (3), `s1041` Quiz 2 (3), and `s1034` HW1 (3). The complete query is preserved below under Reproducibility.

## B3. Drop-lowest interpretation

The syllabus ordering is explicit: "Apply these rules in this order," then R9 is step 3 and R11 is step 5: "After steps 1 to 4, drop... from the quizzes that count." I therefore count a past-due missing quiz as its R9 zero before the drop.

Sensitivity run: treating missing zeros as eligible versus excluding zeros from the two-quiz threshold produced **0 changed quiz percentages and 0 changed current grades**. Four students (`s1012`, `s1026`, `s1033`, `s1039`) have a changed threshold count only (5 versus 4); all still have at least two submitted graded quizzes.

The materially different alternative keeps the R9 zero in the category but permits only submitted quizzes to be dropped. It changes four students: `s1012` 72.71 -> 66.29 (-6.42), `s1026` 88.23 -> 83.73 (-4.50), `s1033` 79.23 -> 74.73 (-4.50), and `s1039` 69.67 -> 68.17 (-1.50). The mean absolute change is 0.36 points across all 47 students, 4.23 among the four moved students, and the maximum is 6.42. Tied minima occur for 18 active accounts; dropping the earliest due tied quiz gives a stable trace and identical arithmetic because quiz possible points are all 10.

## B4. Question coverage

For every student-assessment pair, I compared distinct answered question IDs with the question count in `questions`; duplicate regrade writeback rows were not allowed to increase either count. There are **no partially answered quiz or midterm attempts**. A student either answered all questions or did not attempt the item.

| Assessment | Questions | Complete pairs | Partial pairs | Not attempted pairs |
|---|---:|---:|---:|---:|
| Quiz 1 | 5 | 51 | 0 | 1 |
| Quiz 2 | 5 | 50 | 0 | 2 |
| Quiz 3 | 5 | 51 | 0 | 1 |
| Quiz 4 | 5 | 49 | 0 | 3 |
| Quiz 5 | 5 | 48 | 0 | 4 |
| Quiz 6 | 5 | 0 | 0 | 52 |
| Midterm | 10 | 48 | 0 | 4 |

The nonattempted active past-due items are: `s1012/quiz5`, `s1026/quiz2`, `s1033/quiz3`, `s1039/quiz2`, and `s1044/midterm`. R9 makes each zero. Quiz 6 is future due and is not missing. R10 governs ungraded parts: five complete midterms have one ungraded question and are excluded as whole items; no item is partially answered.

## B5. Regrades

The winning score is selected from `regrades.new_score` by descending `regraded_at`, with `regrade_id` as a deterministic timestamp tie-breaker. All six regrades increase a score (four 4-to-5 and two 1-to-2); none lower a score. Each of the six duplicate `(student_id, question_id)` response pairs maps one-to-one to one regrade record, with matching old and new values, same answer, and same original submission time. This is a data representation problem, not six extra question attempts.

## B6. Cohort scope

There are 52 accounts: 49 active and 3 dropped. Grades and all reporting cohorts use the 47 active human accounts, excluding the three dropped accounts plus `s9001` (`Test Student`) and `s9002` (`Sandbox TA`) as clearly labelled non-student accounts. The report will state that choice and its sensitivity.

For `quiz3_q4`, all accounts show 40 of 51 selecting C, with a 17.6% score rate. Active-only shows **38 of 48** selecting C and a **16.7%** score rate. Active-human shows **36 of 46** selecting C and a **17.4%** score rate. The anomaly remains under every cohort.

## B7. Identity and sections

No normalized duplicate name or email exists. Two operational accounts are evident from their names/emails: `s9001/Test Student/test.student@scholera-inc.com` and `s9002/Sandbox TA/ta-sandbox@scholera-inc.com`; both are active. Section counts are A=27 (25 active), B=22 (21 active), C=3 (3 active). Section C is too small for a stable public average or comparison.

## B8. Course-level item checks

Correct rate means mean `score / question_points`. Discrimination is the percentage-point difference between the top and bottom thirds of the **47 active human** students, ranked by their total scored question percentage; ties use `student_id`. The groups contain 16, 16, and 15 students. A negative value means the lower third outscored the upper third.

| Question | Topic | n | Correct % | Discrimination pp |
|---|---|---:|---:|---:|
| midterm_q1 | arrays | 46 | 78.3 | 50.0 |
| midterm_q2 | linked lists | 46 | 82.6 | 37.5 |
| midterm_q3 | stacks and queues | 46 | 80.4 | 43.8 |
| midterm_q4 | trees | 46 | 78.3 | 37.5 |
| midterm_q5 | hashing | 46 | 80.4 | 31.3 |
| midterm_q6 | recursion | 46 | 60.9 | 22.3 |
| midterm_q7 | linked lists | 46 | 80.9 | 23.8 |
| midterm_q8 | trees | 46 | 74.3 | 30.7 |
| midterm_q9 | recursion | 41 | 53.7 | 12.6 |
| midterm_q10 | stacks and queues | 46 | 80.0 | 22.9 |
| quiz1_q1 | big-o | 47 | 89.4 | 12.1 |
| quiz1_q2 | big-o | 47 | 80.9 | 31.3 |
| quiz1_q3 | arrays | 47 | 87.2 | 12.1 |
| quiz1_q4 | arrays | 47 | 74.5 | 62.5 |
| quiz1_q5 | big-o | 47 | 80.9 | 37.1 |
| quiz2_q1 | linked lists | 45 | 82.2 | 26.2 |
| quiz2_q2 | linked lists | 45 | 71.1 | 40.0 |
| quiz2_q3 | linked lists | 45 | 73.3 | 40.0 |
| quiz2_q4 | linked lists | 45 | 80.0 | 26.2 |
| quiz2_q5 | arrays | 45 | 73.3 | 52.9 |
| quiz3_q1 | stacks and queues | 46 | 73.9 | 30.8 |
| quiz3_q2 | stacks and queues | 46 | 76.1 | 24.2 |
| quiz3_q3 | stacks and queues | 46 | 78.3 | 43.8 |
| quiz3_q4 | trees | 46 | 17.4 | -31.3 |
| quiz3_q5 | trees | 46 | 84.8 | 37.5 |
| quiz4_q1 | hashing | 47 | 83.0 | 17.9 |
| quiz4_q2 | hashing | 47 | 76.6 | 50.0 |
| quiz4_q3 | hashing | 47 | 85.1 | 24.6 |
| quiz4_q4 | hashing | 47 | 83.0 | 17.9 |
| quiz4_q5 | big-o | 47 | 80.9 | 43.8 |
| quiz5_q1 | recursion | 46 | 63.0 | 16.7 |
| quiz5_q2 | recursion | 46 | 65.2 | 17.5 |
| quiz5_q3 | recursion | 46 | 58.7 | 22.9 |
| quiz5_q4 | recursion | 46 | 67.4 | 23.3 |
| quiz5_q5 | heaps | 46 | 78.3 | 24.2 |
| quiz6_q1-q5 | heaps/sorting | 0 | n/a | n/a |

`quiz3_q4` is the only item with both a very low rate and negative discrimination. Its key is B, but 40 of 51 selected C and scored zero; nine selected B and scored two. Preserve recorded scores for official grades and flag the answer-key concern.

All quiz and midterm question-point totals equal their assessment maximums. The syllabus states category weights but no count, due-date, or point-total schedule, so it cannot establish an assessment-calendar mismatch. Title-topic checks find three non-title topics: arrays on Quiz 2, big-o on Quiz 4, and heaps on Quiz 5. They may be intentional retrieval practice; the available syllabus gives no basis to relabel them.

## B9. Requested students

| Student | Rules / data traps touched | Why this is useful |
|---|---|---|
| s1004 | Regrade on `midterm_q7` (4 to 5); late HW2 (1 day); late Quiz 3 (4 days); tie among several 80% quizzes. | Exercises revised score selection and two late-penalty item types. |
| s1007 | Lowest-quiz tie: Quiz 3 and Quiz 5 are both 60%. | Exercises the deterministic drop-tie assumption without altering arithmetic. |
| s1012 | Missing past-due Quiz 5 becomes zero; submitted midterm has an ungraded part and is excluded. | Exercises R9, R10, and the missing-zero/drop ordering. |
| s1018 | Submitted HW3 is ungraded and excluded; weak quiz results on Quizzes 3-5; future Quiz 6 and HW4 remain upcoming. | Supports the student-page evidence, pending-work, and upcoming-work requirements. |

## Reproducibility notes

All counts above are from DuckDB SQL over the read-only database. Key predicates are: `status='active'` for formal grade eligibility; `student_id NOT IN ('s9001','s9002')` for human aggregate statistics; `due_at <= TIMESTAMP '2026-11-20 12:00:00'` for current past-due items; and `ceil(epoch(submitted_at-due_at)/86400.0)` for positive lateness. Response coverage uses `count(distinct question_id)` after joining to `questions`.
