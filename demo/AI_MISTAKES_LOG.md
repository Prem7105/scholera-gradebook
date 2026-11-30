# Genuine AI mistakes log

| Mistake | How detected | Fix |
|---|---|---|
| The independent calculator omitted missing assignments instead of applying zero. It produced `s1005=91.80`, `s1013=90.75`, `s1020=87.85`, and `s1022=71.50`; the engine values were 80.40, 73.95, 74.52, and 63.17. | The independent comparison assertion failed. | Applied R9: "If an item's due date has passed and the student submitted nothing, it counts as 0." The corrected independent implementation matches all 47 grades. |
| An early exact-duplicate inspection query subtracted a count from itself. | The result was implausibly zero despite visible regrade pairs; query review found the formula error. | Replaced it with a grouped logical-duplicate query. |
| An early coverage query joined response rows before counting expected questions, inflating expected midterm count to 11 for regraded students. | Validation against `questions` showed the midterm has 10 questions. | Counted expected questions in a separate relation and answered questions with `count(distinct question_id)`. |
| I summarized nine missing active-student items as eleven. | Re-added the displayed category counts and re-ran the missing-item query. | Corrected all later work to nine and preserved the row-level list below. |
# Continued implementation errors

- I reused `out` for both the output-path argument and a grade dictionary. The first run of `python -m src.run` raised a TypeError before writing CSVs. Fixed by retaining the path as `output_path`; rerun and independent comparison are required below.
- The earlier hand-check document called twelve rows matches without showing category arithmetic. Inspection found it could not substantiate that claim. Those labels are not verification evidence; they must be replaced with raw-row workings before submission.
- A PDF comparison one-liner had an extra closing parenthesis. Python rejected it with SyntaxError; removing that parenthesis let the actual unified diff run. No comparison result was claimed from the failed command.
- The earlier discrimination summary did not use the requested total-score grouping. The new source-only investigation ranks raw total graded points, with deterministic equal-sized end groups, and regenerates all question results. These diagnostic values must not be mixed with the older grouping results.
- The independent calculator read `config/rules.yaml`. A final audit caught that it could share a configuration error with the engine, even though it did not import engine code. It now has separately transcribed constants cited to `docs/syllabus_rules.md`; the all-student comparison was rerun.
- Fresh-clone QA folders under ignored `tmp/` made default pytest discovery collect duplicate test modules from those clones. The final audit reproduced the failure in `python main.py validate`. Added `pytest.ini` with `testpaths = tests` and made the verifier invoke that directory explicitly.
