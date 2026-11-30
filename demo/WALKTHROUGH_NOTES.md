# Walkthrough notes

## Data model and grading flow

`students` identifies accounts and `enrollments` gives section and status. `assessments` supplies category, due time and possible points. Quizzes and the midterm use `questions` and `responses`; assignments use `assignment_submissions`. `regrades` changes a question score and creates revised response rows in six cases.

The production trace has one row for every reporting student and assessment. It preserves source row IDs, applies the latest regrade once, applies the late penalty after scoring, assigns missing past-due work zero, excludes submitted work that is not fully graded, drops an eligible quiz, and writes each weighted contribution. The final grade is the sum of those contributions rounded once.

## Main findings and judgment calls

- Regrade response duplicates are a confirmed representation hazard. Use the latest regrade once. Sum-all moves five grades by up to 2.40 points.
- Quiz 3 question 4 is a suspicious pattern, not a proven wrong key. Recorded scores remain official. The C-key sensitivity moves 32 grades by up to 2.15 points.
- Missing past-due quizzes are zeros before the drop under the selected ordered reading. The other reading moves four grades by up to 6.42 points.
- Test Student, Sandbox TA and dropped enrollments are outside the reporting cohort. Section C has three students, which creates a disclosure risk.
- The syllabus does not define letter bands. Those letters are display assumptions only.

## Likely interview questions

1. Why not sum duplicate responses? The pairs map one-to-one to regrades; R5 says use the most recent score.
2. Why preserve duplicate IDs? They are lineage evidence and expose the bad naive calculation.
3. Why is Quiz 3 question 4 not changed? The answer text is absent, so the key cannot be proved wrong from response patterns alone.
4. Why call grades provisional? Pending submitted items are excluded, so later grading changes denominators or points.
5. Why treat missing work as zero? That is R9.
6. Why allow a missing quiz to drop? R9 occurs before R11. The other reading is measured.
7. What if the instructor says only submitted quizzes drop? Set `drop_reading=B`, regenerate, and use the documented sensitivity.
8. Why rescale weights? R14 requires it when a whole category has nothing counted.
9. Why are the two future items in trace? They explain why the grade excludes them and make the item count auditable.
10. Why is the student page narrow? A student should see only their records.
11. Why are section averages not public? Small sections can reidentify people; grades are sensitive education records.
12. How do you know source data stayed unchanged? Git-template byte checks and SHA-256 manifest run in validation.
13. How does the independent check differ? It reads raw rows using loops and does not import production engine code.
14. Why hand checks too? They test readable arithmetic from source rows, beyond two programs agreeing.
15. What would you improve for production? Confirm policies, finish pending grading, secure access, and make response revisions explicit.
16. Why DuckDB? The supplied export is already a DuckDB database, so read-only SQL avoids an unnecessary copy and keeps joins close to the source.
17. Why Python around SQL? Python keeps the rule configuration, CSV lineage output, document generation, and isolated scenarios readable in one small entry point.
18. What happens with a new export? Run `python main.py validate` first. Source checks intentionally fail if a file changes, so refresh the approved source manifest and rerun profiling before publishing new grades.
19. How are category weights redistributed? Only when an entire category has no counted item. A pending Homework 3 changes the assignment denominator but does not rescale category weights when other assignments count.
20. What did the final audit change? It separated independent constants from engine configuration, restricted test discovery to tracked tests, validates rules before use, and uses atomic replacement for each generated CSV.

## Next work with more time

- Confirm the missing-quiz reading and letter policy with the instructor.
- Review the suspect item text and key with the course author.
- Complete pending grading, regenerate grades, and preserve a change log.
- Add authenticated per-student delivery instead of sharing Markdown artifacts.
