# CS 115 gradebook review

This project turns the supplied read-only gradebook export into current, traceable grades for the 47 active student accounts. It follows the syllabus at its fixed UTC export time, records every item decision in a trace, and keeps ambiguous policy choices visible.

## Run

```powershell
pip install -r requirements.txt
python main.py
python main.py validate
```

`make grades` and `make verify` run the same commands when GNU Make is available. The pipeline opens DuckDB read-only and never writes to `data/`.

## Review commands

```powershell
python -m pytest -q
python main.py explain --student-id s1004
python main.py simulate --late-penalty 0.05
python main.py simulate --no-drop-lowest-quiz
python -m src.diff_grades grades.csv trace/scenarios/late_half_rate.csv
```

Simulations write only under `trace/scenarios/`. Run `python main.py` again to regenerate the official outputs.

## Deliverables

- `grades.csv`: current grade rows with category totals, effective weights, provisional status, and flags.
- `explanations.md`: plain-language explanations for s1004, s1012, and s1007.
- `student_view.md`: the evidence-based page for s1018.
- `professor_view.md`: class learning evidence, data caveats, and actions.
- `reply_to_professor.md`: privacy-aware reply about rankings and section averages.
- `REPORT.md`: concise findings, checks, decisions, and limitations.

## Verification evidence

- `trace/grade_trace.csv`: 47 by 11 item rows with source IDs, regrades, penalties, status, drop reasons, and contributions.
- `docs/hand_checks.md`: raw-row arithmetic for 12 students.
- `docs/data_problems.md`: row-level anomaly evidence and measured impact.
- `docs/sensitivity.md` and `trace/sensitivity.csv`: one-rule-at-a-time policy comparisons.
- `docs/source_checksums.txt`, `trace/facts.json`, `tests/`, and `tools/`: source integrity, generated-fact auditing, and automated checks.

## Rules and structure

`config/rules.yaml` contains adjustable grading rules with citations to `docs/syllabus_rules.md`. `src/run.py` builds grades and the trace. `src/independent_check.py` separately calculates grades from raw tables. `src/scenarios.py` runs isolated policy comparisons.

The source export is unchanged. `python main.py validate` checks source bytes, grade invariants, independent agreement, hand checks, generated facts, document values, and synthetic tests.
