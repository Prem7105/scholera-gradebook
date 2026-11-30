"""Print the first demo segment from official generated outputs."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDENT_ID = "s1004"

with (ROOT / "grades.csv").open(newline="", encoding="utf-8") as handle:
    grade = next(row for row in csv.DictReader(handle) if row["student_id"] == STUDENT_ID)

print(f"{STUDENT_ID}: {grade['grade']}%")
print("Reason: latest regrade counted once; late Quiz 3 dropped; late HW2 deducted.")
print("assessment,status,raw,penalty,after_penalty,dropped,source_row_ids,regrade_ids")
with (ROOT / "trace" / "grade_trace.csv").open(newline="", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        if row["student_id"] == STUDENT_ID:
            fields = ["assessment_id", "status", "raw_score", "penalty_points",
                      "score_after_penalty", "dropped", "source_row_ids", "regrade_ids"]
            print(",".join(row[field] for field in fields))
