# Genuine AI mistakes log

| Mistake | How detected | Fix |
|---|---|---|
| The independent calculator omitted missing assignments instead of applying zero. It produced `s1005=91.80`, `s1013=90.75`, `s1020=87.85`, and `s1022=71.50`; the engine values were 80.40, 73.95, 74.52, and 63.17. | The independent comparison assertion failed. | Applied R9: "If an item's due date has passed and the student submitted nothing, it counts as 0." The corrected independent implementation matches all 47 grades. |
| An early exact-duplicate inspection query subtracted a count from itself. | The result was implausibly zero despite visible regrade pairs; query review found the formula error. | Replaced it with a grouped logical-duplicate query. |
| An early coverage query joined response rows before counting expected questions, inflating expected midterm count to 11 for regraded students. | Validation against `questions` showed the midterm has 10 questions. | Counted expected questions in a separate relation and answered questions with `count(distinct question_id)`. |
| I summarized nine missing active-student items as eleven. | Re-added the displayed category counts and re-ran the missing-item query. | Corrected all later work to nine and preserved the row-level list below. |
