# Adversarial self-review

I treated this as a rejection review and re-ran source-derived checks rather than relying on the earlier summaries.

| Priority | Finding | Fix or disposition | Evidence |
|---|---|---|---|
| P0 | A submitted future item could be classified before its future status. | Fixed: future status now overrides submission classification and remains excluded. | 33 synthetic tests include a submitted future item. |
| P0 | The scenario runner initially emitted large scenario trace files and test artifacts. | Fixed: scenarios save grades and measured JSON only; temporary CLI/test simulation files are ignored. | `python main.py validate` checks official-file isolation. |
| P1 | Earlier hand checks stated matches without enough arithmetic. | Replaced with source rows, category totals, exact-fraction calculation and 12 checks. | `docs/hand_checks.md`; verifier reports 12/12. |
| P1 | The first independent implementation omitted R9 missing assignment zeros. | Fixed and preserved in the genuine mistake log. | Independent check matches 47 grades. |
| P1 | The independent calculator shared the production YAML configuration. | Fixed: it now uses separately transcribed, cited syllabus constants and never reads config or production engine code. | Final audit reran the 47-grade comparison. |
| P1 | Fresh-clone folders under ignored `tmp/` could be collected as duplicate pytest modules. | Fixed: pytest discovery is restricted to tracked `tests/`, and validation invokes it explicitly. | Final audit reproduced the old failure, then reran validation. |
| P1 | Invalid rule configuration would fail only while grading, and a CSV interruption could expose a truncated file. | Fixed: rules are validated before building; each CSV is written to a same-directory temporary file and atomically replaced. | Synthetic validation tests and full regeneration. |
| P2 | The suite needed direct evidence that started-day ceiling was not an accidental implementation choice. | Checked in an isolated clone by mutating `ceil` to `floor`; the boundary suite failed for 1 second, 1 minute, 1 hour, and 1 day plus 1 second late. | Final competitive audit, 2026-11-30; mutation copy remained under ignored `tmp/`. |
| P2 | Letter cutoffs are not in the syllabus. | Kept letters only as explicitly assumed display bands. | `docs/open_questions.md`. |
| P2 | The question screen can be influenced by item-in-total correlation and pending evidence. | Documented method and limits; it does not change official scores. | A9 in `docs/data_problems.md`. |
| P3 | The template CSV and Markdown checkout bytes differ on this Windows checkout because of Git line-ending filters. | Integrity compares checkout bytes to `git cat-file --filters` and immutable Git blob hashes, then also verifies `git diff` for `data/` is empty. | `tools/source_integrity.py`. |

## Re-derivation checks

- Latest regrades are selected by `regraded_at`, then ID. Six duplicate response groups map one-to-one to six regrades.
- Trace has 47 × 11 rows. Both future items appear as excluded for every reporting student.
- Trace weighted contributions sum to each published grade at the final two-decimal precision.
- Every reporting student has one grade row; dropped and labelled operational accounts are excluded under the documented cohort rule.
- Scenario output is isolated from official files; source checksums, independent implementation, hand arithmetic, document rendering and pytest all run in one command.
- `student_view.md` contains only `s1018`; public-facing pages have no named class ranking.
- No answer key is revealed for future items. Quiz 3 question 4 has an alternate sensitivity only.

## Internal rubric

| Area | Available | Score | Evidence |
|---|---:|---:|---|
| Grading correctness | 30 | 28 | Trace, independent match, hand checks, and boundaries tested; unresolved syllabus interpretations remain explicit. |
| Data-quality investigation | 20 | 19 | Row-level register, measured scenarios, question screen, cohort analysis. |
| Automated and independent verification | 15 | 14 | 33 synthetic tests, source checks, deterministic output and independent loop. |
| Explainability and lineage | 10 | 10 | Source and regrade IDs plus item contributions in the trace. |
| Student and professor insights | 10 | 9 | Evidence-limited pages; no final outcome prediction. |
| Demo readiness | 10 | 9 | Script, checklist, helper, notes, and genuine mistake log; recording remains manual. |
| Privacy and communication | 5 | 5 | Student isolation, no public rank, small-cell caveat. |
| Total | 100 | 94 | No unresolved P0 or P1 issue. |

Residual risks: the course author must decide the Quiz 3 question 4 key and missing-quiz interpretation. Pending scores mean current grades can change. A static Markdown submission is not an authenticated student delivery system.
