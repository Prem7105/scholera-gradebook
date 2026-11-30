# Engineering review notes

This is a lightweight export processor, not a production LMS. I used the following public guidance to decide which reliability improvements were justified without adding a framework.

| Source | Principle used | Finding here | Decision |
|---|---|---|---|
| [pytest good integration practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html) | Keep tests in a dedicated path and make discovery explicit. | Ignored fresh clones under `tmp/` were collected as duplicate modules. | Implemented `pytest.ini` and explicit `pytest -q tests`. |
| [dbt data tests](https://docs.getdbt.com/docs/build/data-tests) | Assertions should expose failing records and protect data-model expectations. | Grade invariants, source integrity, trace reconciliation and synthetic rule cases were already lightweight equivalents. | Retained the existing checks instead of adding dbt. |
| [OpenLineage overview](https://openlineage.io/docs/) | A run should make inputs and outputs traceable. | A full lineage service would be disproportionate for one export. | Retained source IDs, regrade IDs, statuses and contributions in `trace/grade_trace.csv`. |
| [Google code review standard](https://google.github.io/eng-practices/review/reviewer/standard.html) | Changes should improve code health, not add polish for its own sake. | Rule configuration errors and interrupted file writes had unclear failure behavior. | Implemented early configuration validation and atomic per-file CSV replacement. |

## Deliberately rejected

- dbt, Great Expectations, Soda, OpenLineage services, orchestration and containers: useful at larger scale, but unnecessary dependencies for a fixed DuckDB export.
- A database migration or a new framework: the current Python and DuckDB design is easier to review in a take-home.
- Live ingestion: the assignment supplies a dated snapshot, so reproducible snapshot processing is the relevant requirement.

## Remaining boundary

Atomic replacement protects each generated CSV from partial writes. The full set of Markdown pages is generated after the grade files; if that later step fails, `python main.py validate` detects stale facts or pages. A multi-file transaction would add complexity without changing the fixed-export grading result.
