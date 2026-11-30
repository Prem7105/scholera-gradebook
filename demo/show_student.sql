-- Run from the repository root with DuckDB CLI.
SELECT student_id, grade, provisional, data_flags
FROM read_csv_auto('grades.csv')
WHERE student_id = 's1004';

SELECT assessment_id, source_row_ids, original_score, effective_score,
       regrade_ids, late_days, penalty_points, score_after_penalty,
       dropped, counted, weighted_contribution, exclusion_reason
FROM read_csv_auto('trace/grade_trace.csv')
WHERE student_id = 's1004'
ORDER BY due_at;

SELECT 's1004: the latest midterm regrade is used once; late Quiz 3 is dropped; HW2 keeps its late deduction.' AS reason;
