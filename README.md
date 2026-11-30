# CS 115 gradebook review

This repository calculates a current, traceable grade for the 47 active human students in the supplied export. It follows the syllabus at its fixed UTC export time, keeps every item in the trace, documents uncertainty, and separates recorded official grades from counterfactual sensitivity runs.

## Run

```powershell
pip install -r requirements.txt
python main.py
python main.py validate
```

`make grades` and `make verify` call the same commands when GNU Make is available. `python main.py` regenerates official outputs. It never writes to `data/` and opens DuckDB read-only.

Useful review commands:

```powershell
python main.py explain --student-id s1004
python main.py simulate --late-penalty 0.05
python main.py simulate --no-drop-lowest-quiz
python -m src.diff_grades grades.csv trace/scenarios/late_half_rate.csv
```

Simulations write only under `trace/scenarios/`; rerun `python main.py` to restore all generated reviewer pages and official files.

## Deliverables

- `grades.csv`: one current grade per reporting-cohort student, with category totals, weights, flags, and provisional status.
- `trace/grade_trace.csv`: 47 by 11 item rows, including source IDs, regrade IDs, original/effective score, lateness, penalty, counting status, reason, drop reason, and contribution.
- `explanations.md`, `student_view.md`, `professor_view.md`, `reply_to_professor.md`, and `REPORT.md`: required reviewer and audience pages.
- `docs/data_problems.md`, `docs/sensitivity.md`, `docs/hand_checks.md`, and `docs/open_questions.md`: evidence and decisions.
- `trace/facts.json`, `trace/sensitivity.csv`, `trace/question_quality.csv`, and `docs/source_checksums.txt`: generated verification inputs.
- `demo/`: the five-minute recording kit.

## Code map

- `config/rules.yaml`: every adjustable grading rule. Comments cite `docs/syllabus_rules.md`.
- `src/run.py`: production grade and lineage build.
- `src/independent_check.py`: separate loop implementation that does not import the engine.
- `src/scenarios.py`: isolated sensitivity scenarios.
- `src/checks.py`, `tests/`, and `tools/`: verification, synthetic cases, source checksums, and document fact audit.

The source export is intentionally unchanged. `docs/source_checksums.txt` records immutable Git blob hashes from the template commit and `python main.py validate` checks them.
