# Recording preparation

## Before screen recording

- [ ] In a terminal at the repository root, run `python main.py validate`.
- [ ] Open `docs/data_problems.md` at A4, A5, and A2.
- [ ] Open `student_view.md`, `professor_view.md`, and `demo/AI_MISTAKES_LOG.md`.
- [ ] Keep `trace/grade_trace.csv` and `grades.csv` available for the first segment.
- [ ] Use `duckdb data/gradebook.duckdb < demo/show_student.sql` once before recording to confirm the CLI is installed.
- [ ] Set terminal zoom so source IDs and penalties are readable.

## Live commands

```powershell
python main.py validate
duckdb data/gradebook.duckdb < demo/show_student.sql
python main.py simulate --late-penalty 0.05
python -m src.diff_grades grades.csv trace/scenarios/cli_simulation.csv
python main.py
```

The restore command regenerates official files. The simulation writes only `trace/scenarios/cli_simulation.csv`.

## Dry run timing

| Segment | Target |
|---|---:|
| s1004 | 15 sec |
| data flow | 45 sec |
| three data findings | 90 sec |
| two pages | 60 sec |
| rule change | 45 sec |
| AI mistake | 30 sec |
| deliberate omissions | 15 sec |
| Total | 300 sec |

## If a command fails

- Run `python main.py validate` and read the first assertion failure.
- If a simulation file is absent, rerun the exact simulation command before `diff_grades`.
- If DuckDB CLI is absent, use `python main.py explain --student-id s1004` and show the same trace fields.
- Do not edit source data or improvise a result. State that the check failed and show the failing command.
