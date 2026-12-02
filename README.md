# Scholera — Explainable Gradebook

**Every grade has evidence. Every decision is traceable.**

A reproducible, evidence-driven grading pipeline that turns raw academic records into explainable current grades, actionable learning insights, and measurable grading-policy simulations.

Developed by **Prem Yadav** for the **Scholera Data Engineering Internship Take-Home Assignment**.

**[Watch the demo video](https://youtu.be/jrc3zGXvd1E)** · [Technical report](REPORT.md) · [Data quality investigation](docs/data_problems.md) · [Assignment deliverables](#assignment-deliverables)

## Results at a glance

| Metric | Result |
| --- | ---: |
| Eligible students | 47 |
| Independent grade comparisons matched | 47/47 |
| Raw-data hand checks | 12 |
| Assessment-level trace records | 517 |
| Original source data | Unchanged |

## Key features

- **Explainable grading:** trace each grade to source IDs, effective scores, penalties, dropped assessments, and weighted contributions.
- **Configurable grading rules:** separate syllabus policies and documented assumptions from implementation.
- **Independent verification:** recalculate grades from raw tables without importing the primary engine or its configuration.
- **Data quality investigation:** distinguish confirmed defects, suspicious patterns, legitimate syllabus situations, and unresolved policy interpretations.
- **Isolated policy simulations:** measure the impact of grading-rule changes without overwriting official results.
- **Actionable reports:** identify learning priorities and distinguish missing work, pending grading, and upcoming assessments.
- **Privacy-conscious reporting:** avoid public named rankings and recommend withholding small-section statistics.

## Technology stack

Python · DuckDB · SQL · YAML (PyYAML) · Pytest · CSV · Markdown

## Architecture

```text
Original course export (read-only DuckDB)
    |
    +--> Eligibility and cohort validation
    |       |
    |       +--> Effective question and assessment scores
    |               |
    |               +--> Configurable syllabus rules
    |                       |
    |                       +--> Official grades and assessment trace
    |                       +--> Student and professor reports
    |                       +--> Isolated policy simulations
    |
    +--> Independent grade calculator
             |
             +--> Compare with official grades
```

Students and enrollments establish eligibility. Assessments and questions define the scoring structure; responses, assignment submissions, and regrades supply the evidence. The engine resolves effective scores, applies syllabus rules, and records assessment-level decisions. A separate implementation checks the resulting grades.

The original export is never edited.

## Getting started

Clone the repository and install dependencies:

```bash
git clone https://github.com/Prem7105/scholera-gradebook.git
cd scholera-gradebook
python -m pip install -r requirements.txt
```

Generate official grades and reports:

```bash
python main.py
```

Validate the implementation and run automated tests:

```bash
python main.py validate
python -m pytest -q
```

GNU Make users can also run `make grades` and `make verify`.

## Grading rules

All calculations use the supplied syllabus and its fixed export time: **November 20, 2026, 12:00 UTC**.

| Category | Weight |
| --- | ---: |
| Quizzes | 30% |
| Assignments | 40% |
| Midterm | 30% |

The pipeline applies the latest regrade once, deducts 10% of possible points per started late day (capped at 50%), counts past-due missing work as zero, excludes submitted but ungraded assessments and upcoming work, and drops the lowest eligible quiz when at least two quizzes count. If an entire category is unavailable, its weight is redistributed proportionally.

Dropped enrollments and identified non-student accounts are excluded. Tied quiz percentages use the earliest due assessment as the documented tie-break. Missing quizzes count as zero before the drop under the selected interpretation; the alternative is measured separately.

See [grading configuration](config/rules.yaml), [syllabus rule references](docs/syllabus_rules.md), and [documented assumptions](docs/open_questions.md).

## Explain a grade

```bash
python main.py explain --student-id s1004
```

Student `s1004` has a current grade of **73.27%**.

| Category | Weighted contribution (pp) |
| --- | ---: |
| Quizzes | 24.00 |
| Assignments | 27.07 |
| Midterm | 22.20 |
| **Total** | **73.27** |

Quiz 3 was penalized for lateness and then dropped; Homework 2 received a late deduction; the revised midterm question score was counted once.

See [individual explanations](explanations.md) and the [assessment trace](trace/grade_trace.csv).

## Data quality findings

### Three major findings

| Finding | Evidence and treatment |
| --- | --- |
| Duplicate regrade writebacks | Six response pairs contain original and revised scores. Summing both would change five grades by up to 2.40 percentage points. The latest score counts once; both source IDs remain traceable. |
| Suspicious Quiz 3 scoring | 36 eligible respondents chose C, while eight chose recorded key B. The item shows negative discrimination. An alternative key moves 32 grades by up to 2.15 percentage points, but the question wording is unavailable, so recorded scores remain official. |
| Non-student accounts | Test Student and Sandbox TA are marked active. Including them raises Section A and B means by approximately 0.94 and 0.91 percentage points respectively. Both accounts and three dropped enrollments are excluded. |

### Measured sensitivity

| Counterfactual treatment | Grades changed | Maximum absolute change (pp) |
| --- | ---: | ---: |
| Omit missing assignments rather than count zeros | 4 | 16.80 |
| Alternative missing-quiz drop interpretation | 4 | 6.42 |
| Remove late penalties | 15 | 6.00 |
| Sum duplicate regrade records | 5 | 2.40 |
| Treat option C as the Quiz 3 question 4 key | 32 | 2.15 |

These are one-treatment-at-a-time counterfactuals, not all confirmed data defects. **pp** means percentage points.

The [complete anomaly register](docs/data_problems.md) includes actual source rows, queries, pending-grade treatment, account scope, timestamp conventions, topic mapping, and question-quality diagnostics. See also [sensitivity analysis](docs/sensitivity.md) and [scenario results](trace/sensitivity.csv).

## Grading-policy simulation

Test policy changes without altering the official gradebook:

```bash
python main.py simulate --late-penalty 0.05
```

| Result | Value |
| --- | ---: |
| Daily penalty | 10% to 5% |
| Students affected | 15 |
| Maximum increase | 3.00 pp |
| Example: s1034 | 73.50% to 76.50% |

Other review commands:

```bash
python main.py simulate --no-drop-lowest-quiz
python -m src.diff_grades grades.csv trace/scenarios/late_half_rate.csv
```

Simulations write only under `trace/scenarios/`. Official grades and assessment traces are preserved. Run `python main.py` to regenerate the official outputs.

## Assignment deliverables

| Deliverable | Purpose |
| --- | --- |
| [grades.csv](grades.csv) | Current grades, category totals, effective weights, and provisional flags |
| [explanations.md](explanations.md) | Plain-language explanations for s1004, s1012, and s1007 |
| [student_view.md](student_view.md) | Question-level learning evidence, pending grading, and upcoming assessments for s1018 |
| [professor_view.md](professor_view.md) | Class learning evidence, course-quality concerns, and outreach priorities |
| [reply_to_professor.md](reply_to_professor.md) | Privacy-aware response about rankings and section averages |
| [REPORT.md](REPORT.md) | Findings, verification methods, decisions, and limitations |
| [grade_trace.csv](trace/grade_trace.csv) | Assessment-level audit trail with source evidence |
| [Demo video](https://youtu.be/jrc3zGXvd1E) | Technical walkthrough and live policy simulation |

## Verification and reliability

The implementation uses complementary checks rather than relying on a single calculation:

- Independent calculation of all 47 eligible grades using raw tables.
- Twelve hand calculations using original question and submission records.
- Automated tests for grading boundaries, duplicates, quiz drops, exclusions, and weight redistribution.
- Source checksums and deterministic output checks.
- Grade and trace consistency, generated-document checks against structured facts, and simulation isolation checks.

Supporting evidence: [hand checks](docs/hand_checks.md), [independent calculator](src/independent_check.py), [tests](tests/), [source checksums](docs/source_checksums.txt), and [structured facts](trace/facts.json).

### What AI got wrong

An AI-assisted independent calculator initially omitted missing assignments instead of counting them as zero. For student s1013, this produced 90.75% instead of 73.95%.

The disagreement between implementations exposed the mistake. After correcting the syllabus treatment, all 47 grades matched. The [counterfactual results](trace/scenarios/missing_assignments_excluded.json) quantify the impact.

AI accelerated development; independent verification helped detect errors.

## Repository structure

```text
scholera-gradebook/
├── config/                 # Configurable grading policies
├── data/                   # Original, unchanged source export
├── docs/                   # Evidence, assumptions, and verification
├── queries/                # SQL queries
├── src/                    # Grading, analysis, and reporting
├── tests/                  # Automated tests
├── tools/                  # Verification utilities
├── trace/                  # Audit evidence and isolated simulations
├── main.py                 # Command-line entry point
├── starter.py              # Supplied starter example
├── grades.csv              # Official current grades
├── explanations.md         # Individual grade explanations
├── student_view.md         # Student report
├── professor_view.md       # Professor report
├── reply_to_professor.md   # Privacy-aware response
├── REPORT.md               # Technical report
├── requirements.txt        # Python dependencies
├── pytest.ini              # Test configuration
└── Makefile                # Reproduction shortcuts
```

Core modules: [grading pipeline](src/run.py), [independent calculation](src/independent_check.py), and [policy scenarios](src/scenarios.py).

## Design decisions and future scope

- Preserve recorded scores until sufficient evidence supports a correction.
- Document grading ambiguities and quantify alternatives rather than silently choosing a policy.
- Separate missing work and pending grading from demonstrated learning difficulties.
- Avoid public named rankings and small-section disclosure.
- Treat grades as a fixed-export snapshot, not a prediction of final results. Letter bands are assumed display labels, not syllabus-defined grades.

Next steps would include instructor confirmation of the suspicious question and quiz-drop interpretation, completion of pending grading, and registrar review of disclosure policies. A real deployment would require authentication and student-specific access controls; these Markdown reports do not implement them.

## Author

**Prem Yadav** · [GitHub](https://github.com/Prem7105)

Developed for the Scholera Data Engineering Internship Take-Home Assignment.

---

*The goal is not simply to calculate grades, but to make them understandable, verifiable, and useful.*
