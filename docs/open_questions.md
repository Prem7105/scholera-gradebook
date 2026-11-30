# Evidence ledger and open questions

All requested investigations are resolved or explicitly ASSUMED below. No implementation task is hidden as an assumption.

## PDF versus original README: resolved

A line diff of extracted PDF text against `git show a515d4e:README.md` was run and reviewed. No requirement, filename or deliverable differs. Presentation differences: PDF page headers and role title, explicit starter-repository link, a note that the README contains the brief, expanded setup link, absent Markdown formatting, and the README-only DuckDB documentation hyperlink. The PDF remains ignored under tmp; neither its full text nor the PDF is committed.

## Exact syllabus statements: resolved

`data/syllabus.md:11`:

> Apply these rules in this order.

`data/syllabus.md:13`:

> 1. **Score each item.** For a quiz or the midterm, the item's score is the sum of its question scores. If something was regraded, use the most recent score.

`data/syllabus.md:14`:

> 2. **Late penalty.** For each day late, take off 10% of the item's possible points (so 10 points on a 100-point assignment), up to 50%. Any part of a day counts as a full day, so 1 minute late is 1 day late. Lateness is `submitted_at` compared with `due_at`.

`data/syllabus.md:15`:

> 3. **Missing work.** If an item's due date has passed and the student submitted nothing, it counts as 0.

`data/syllabus.md:16`:

> 4. **Not graded yet.** If a student submitted an item but any part of it hasn't been graded yet, the whole item doesn't count yet. Leave it out. Don't count it as 0.

`data/syllabus.md:17`:

> 5. **Drop the lowest quiz.** After steps 1 to 4, drop each student's single lowest quiz, by percentage, from the quizzes that count. Only do this if the student has at least 2 quizzes that count.

`data/syllabus.md:18`:

> 6. **Category score.** Points earned divided by points possible, over the items that count in that category.

`data/syllabus.md:19`:

> 7. **Current grade.** The weighted average of the category scores. If a category has nothing that counts yet, leave it out and scale the other weights up so they add to 100%.

`data/syllabus.md:21`:

> Students who dropped the course don't get a grade.

`data/syllabus.md:23`:

> All times are in UTC. Grades are calculated as of the export time: **2026-11-20 12:00 UTC**.

Schema corroboration: `data/SCHEMA.md:28`: "All times are UTC." Quiz lateness uses the general item rule; quizzes are explicitly items in line 13. Started days are elapsed 24-hour intervals rounded up, not calendar-midnight crossings.

## Assumptions retained

- Missing zero is counted before dropping and toward the minimum: reading A follows the stated order; B and zero-excluded thresholds are measured.
- Ties drop by due date, then ID. Equal maxima make tied choice grade-neutral here.
- A missing question within an attempted item is treated as incomplete and excluded. No partial attempts exist in this export.
- Scores are floored at zero after deductions; no observed score reaches that floor through a penalty.
- Letter bands in config are display assumptions; the syllabus does not define them.
- Non-student exclusions are based on literal Test Student and Sandbox TA labels.
- Topic triage thresholds and total-score discrimination grouping are diagnostic assumptions.
- Student future range assumes unchanged existing marks and on-time future work; it is an envelope, not a prediction.

## Regrades: resolved

No decreasing regrade. Every duplicate response pair maps one-to-one to a regrade. Exact rows and query: A4 in `docs/data_problems.md`.

## All question discrimination results: resolved

The complete question table is A9 in `docs/data_problems.md` and `trace/question_quality.csv`. Earlier grouped figures used a different grouping denominator; the reproducible method now uses total raw scored points, as requested. Monitor flags are not claims of broken questions.

## Selected students: resolved

- s1004: quiz3 (late, dropped=True); hw2 (late, dropped=False); midterm (duplicate_regrade_response, dropped=False).
- s1007: quiz3 (counted, dropped=True).
- s1012: midterm (awaiting_grading, dropped=False); quiz5 (missing_past_due, dropped=True).
- s1018: quiz4 (counted, dropped=True); hw3 (awaiting_grading, dropped=False).

All selected students also have recorded Quiz 3 evidence and future items. Why the assignment author selected these IDs cannot be known; these are observable cases, not inferred intent.

## Boundary and timezone: resolved

No source submission is within one minute of the deadline or a nonnegative multiple of one day late. `src/investigate.py:collect` tests all source rows. The UTC interpretation is explicit; inconsistent local-clock readings are stress tests, with all affected students and penalties retained in scenario traces.
