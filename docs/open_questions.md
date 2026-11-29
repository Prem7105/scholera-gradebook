# Evidence ledger and open questions

**Status summary:** (a), (b), (c), (d), (e), and (f) are resolved except the zero/minimum-two definition, which remains **ASSUMED**. The alternate-key, regrade-sum, late-rounding, cohort, and missing-assignment grade-impact sensitivity runs are **NOT DONE**; see `docs/sensitivity.md`.

## (a) PDF and README

**Result: none.** I fetched `tmp/pdfs/assignment.pdf`, extracted all three pages with `pypdf`, and compared the text against `README.md`. The PDF adds only page headers and “Everything you need is in that repo, including this brief as its README.” It adds no requirement, filename, or deliverable. Sources: fetched PDF and `README.md`.

## (b) Syllabus wording

- Time: “All times are in UTC. Grades are calculated as of the export time: **2026-11-20 12:00 UTC**.” Source: `data/syllabus.md:23`; schema confirmation: `data/SCHEMA.md:28`.
- Quiz lateness: “For each day late, take off 10% of the item's possible points … up to 50%.” An earlier line says, “For a quiz or the midterm, the item's score is the sum of its question scores”; this establishes that quizzes are items. Source: `data/syllabus.md:13-14`.
- Started days: “Any part of a day counts as a full day, so 1 minute late is 1 day late.” Source: `data/syllabus.md:14`.
- Ordering: “Apply these rules in this order.” Missing work is step 3: “If an item's due date has passed and the student submitted nothing, it counts as 0.” Drop is step 5: “After steps 1 to 4, drop each student's single lowest quiz, by percentage, from the quizzes that count. Only do this if the student has at least 2 quizzes that count.” Source: `data/syllabus.md:11,15,17`.
- Zero and minimum: **ASSUMED.** The syllabus does not explicitly define whether R9's zero is a “quiz that counts.” This submission uses reading A because the zero is created before the ordered drop step.

## (c) Regrades

**Result: none lower a score.** `regrades` has four 4-to-5 changes (`rg002`, `rg003`, `rg004`, `rg006`) and two 1-to-2 changes (`rg001`, `rg005`). Query: `SELECT regrade_id, old_score, new_score FROM regrades ORDER BY regrade_id`.

## (d) Item quality screen

Active-human cohort (47 students); correct rate is mean score/points and discrimination is top-third minus bottom-third percentage points. Source/query: read-only `questions`, `responses`, `regrades`, `enrollments`; exact method in `docs/phase0_addendum.md`.

| Question | Correct % | Disc. pp | Flag |
|---|---:|---:|---|
| midterm_q1-q10 | 78.3,82.6,80.4,78.3,80.4,60.9,80.9,74.3,53.7,80.0 | 50.0,37.5,43.8,37.5,31.3,22.3,23.8,30.7,12.6,22.9 | q9 monitor |
| quiz1_q1-q5 | 89.4,80.9,87.2,74.5,80.9 | 12.1,31.3,12.1,62.5,37.1 | q1,q3 monitor |
| quiz2_q1-q5 | 82.2,71.1,73.3,80.0,73.3 | 26.2,40.0,40.0,26.2,52.9 | none |
| quiz3_q1-q5 | 73.9,76.1,78.3,17.4,84.8 | 30.8,24.2,43.8,-31.3,37.5 | q4 broken-key evidence |
| quiz4_q1-q5 | 83.0,76.6,85.1,83.0,80.9 | 17.9,50.0,24.6,17.9,43.8 | none |
| quiz5_q1-q5 | 63.0,65.2,58.7,67.4,78.3 | 16.7,17.5,22.9,23.3,24.2 | none |
| quiz6_q1-q5 | n=0 | n/a | future, unscored |

## (e) Selected students

| Student | Evidence |
|---|---|
| s1004 | R5 regrade `midterm_q7` 4->5; R6 late HW2 (1 day) and Quiz 3 (4 days); tied 80% quizzes. |
| s1007 | R11 lowest-quiz tie: Quiz 3 and Quiz 5 both 60%. |
| s1012 | R9 missing Quiz 5 zero, then dropped under reading A; R10 submitted midterm with an ungraded part. |
| s1018 | R10 ungraded HW3; Quiz 3/4/5 scores 4/10, 2/10, 4/10; Quiz 6/HW4 future. |

## (f) Late-day boundary and timezone

**Result: none.** Query tested every positive `(submitted_at - due_at)` against every multiple of 86,400 seconds with a 60-second tolerance; no row matched. The source states all times are UTC. Converting both instants correctly to another timezone produces the same duration and penalty; interpreting only one timestamp in a different timezone is invalid and has no alternate penalty to report.
