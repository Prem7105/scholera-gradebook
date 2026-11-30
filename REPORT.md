# Gradebook review

## Findings and measured effects

Official grades follow the recorded scores and ordered syllabus. The comparisons below change one treatment at a time. They mix defects, uncertain interpretations and ordinary syllabus situations; they are not all data errors.

| Comparison | Moved | Mean abs pp | Max abs pp |
|---|---|---|---|
| missing_assignments_excluded | 4 | 1.060851 | 16.80 |
| drop_B | 4 | 0.360000 | 6.42 |
| late_no_penalty | 15 | 0.701702 | 6.00 |
| regrade_sum | 5 | 0.178723 | 2.40 |
| alternate_key_C | 32 | 1.075957 | 2.15 |

Summing regrade writebacks is a confirmed double-counting risk. The alternative key is only a suspicion. Missing zeros, late deductions and pending exclusions are legitimate rules. The full classified register, exact source IDs, queries, section effects and limitations are in `docs/data_problems.md`.

## How I checked the work

The independent loop implementation reads raw tables without importing the engine. It matches every eligible grade. Hand arithmetic uses raw question and assignment rows, manually entered category totals, and exact fraction checks. Synthetic fixtures cover boundaries, duplicates, drops, exclusions and rescaling. Verification checks deterministic bytes, trace totals, eligibility, source hashes, scenarios and generated document equality against structured facts. See `docs/hand_checks.md`, `tests/test_rules.py` and `docs/self_review.md`.

## Decisions and assumptions

The export and all deadlines are UTC, explicitly stated in the syllabus. Missing work becomes zero before the quiz drop (reading A). The minimum counts those zeros. Both alternatives are measured. Test Student and Sandbox TA are excluded by account labels and enrollment evidence, along with dropped students. Recorded question scores remain official, including the suspect key. Tied quiz percentages drop the earliest due item. A missing question in an attempted item is conservatively treated as incomplete grading; no such partial attempt exists in this export. Scores are floored at zero after penalties. Letter bands are assumed display labels, not syllabus-defined grades. Question diagnostics use total scored points and deterministic student-ID ties for top/bottom groups; missing work can affect group membership. These diagnostics cannot prove causes.

## What I left out and would do next

No named ranking is public. The student page contains only its own evidence and no upcoming keys. Pending or missing work is not called misunderstanding. No question key or topic tag was silently corrected. No final-grade promise is made. Next, confirm the suspect item with the course author, complete pending grading, confirm drop and letter policies, and have the registrar review disclosure. The data is a fixed export, not a live LMS. A real deployment needs authentication and per-student access controls; Markdown files do not provide those.

Reproduce with `python main.py` and `python main.py validate`. Detailed assumptions and source quotes are in `docs/open_questions.md`.
