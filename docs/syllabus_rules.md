# Syllabus rules used by the grade engine

Source: `data/syllabus.md`, read on 2026-11-30. Quotes below are exact unless
marked **ASSUMED**.

| ID | Atomic rule | Source / decision |
|---|---|---|
| R1 | Quizzes have a 30% course weight. | "Quizzes | 30%" |
| R2 | Assignments have a 40% course weight. | "Assignments | 40%" |
| R3 | The midterm has a 30% course weight. | "Midterm | 30%" |
| R4 | A quiz or midterm item score is the sum of its question scores. | "For a quiz or the midterm, the item's score is the sum of its question scores." |
| R5 | A regraded question uses its most recent score. | "If something was regraded, use the most recent score." The engine selects by `regraded_at`, then `regrade_id` only if timestamps tie; it never relies on response-row order. |
| R6 | Each started late day deducts 10% of the item's possible points, with a maximum 50% deduction. | "For each day late, take off 10% of the item's possible points ... up to 50%." |
| R7 | Any positive lateness rounds up to a full day. | "Any part of a day counts as a full day, so 1 minute late is 1 day late." Implemented as `ceil((submitted_at - due_at) / 24 hours)` when positive. |
| R8 | Lateness compares submission time with due time. | "Lateness is `submitted_at` compared with `due_at`." |
| R9 | A past-due item with no submission is a zero. | "If an item's due date has passed and the student submitted nothing, it counts as 0." |
| R10 | A submitted item with any ungraded part is excluded, not zero. | "If a student submitted an item but any part of it hasn't been graded yet, the whole item doesn't count yet. Leave it out. Don't count it as 0." |
| R11 | Drop one lowest counting quiz by post-penalty percentage when at least two quizzes count. | "After steps 1 to 4, drop each student's single lowest quiz, by percentage, from the quizzes that count. Only do this if the student has at least 2 quizzes that count." |
| R12 | A category score is earned points divided by possible points over counted items. | "Points earned divided by points possible, over the items that count in that category." |
| R13 | Current grade is the weighted average of category scores. | "The weighted average of the category scores." |
| R14 | Categories with no counted items are omitted and the remaining weights are rescaled to 100%. | "If a category has nothing that counts yet, leave it out and scale the other weights up so they add to 100%." |
| R15 | Dropped students do not receive a grade. | "Students who dropped the course don't get a grade." |
| R16 | All grading is fixed at the export timestamp in UTC. | "All times are in UTC. Grades are calculated as of the export time: **2026-11-20 12:00 UTC**." |

## Assumptions and documented edge cases

| ID | Case | Decision and reason |
|---|---|---|
| A1 | Assignment scoring | **ASSUMED.** Assignments have no question rows; `SCHEMA.md` says their `score` is stored on `assignment_submissions`. Use that score, then R6. |
| A2 | A missing quiz and R11's "quizzes that count" | Treat R9's zero as a counting quiz before R11. The ordered instruction says apply steps 1-4 before dropping. The alternate reading is measured in `docs/phase0_addendum.md`. |
| A3 | Tied lowest quizzes | **ASSUMED.** Drop the earliest due tied quiz for a deterministic trace. Every quiz has the same possible points, so this changes no numeric grade. There are 18 active students with tied minima. |
| A4 | Multiple assignment submissions | **ASSUMED, no current impact.** No student has more than one submission for an assignment. If one appears later, flag it rather than silently choose a row. |
| A5 | Response-row duplicates after regrades | **ASSUMED from R5 plus data evidence.** Use the latest `regrades` score once. Six duplicated response pairs are revised copies, not extra questions. |
| A6 | Test and sandbox accounts | **ASSUMED for aggregate reporting only.** Keep active accounts in the formal grade output because R15 only excludes dropped students. Exclude `s9001` (`Test Student`) and `s9002` (`Sandbox TA`) from human cohort statistics and label the sensitivity. |
