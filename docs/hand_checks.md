# Hand arithmetic from raw records

The category numerators, denominators and rounded hand results in `docs/hand_arithmetic.json` were entered after inspecting the source rows. This renderer checks that arithmetic using exact fractions; it does not import or call the engine. Raw question scores are shown below, including old and revised copies. Use the latest regrade once. Grades match at the published two-decimal precision, not at an invented infinite precision.

Raw queries: `SELECT * FROM responses WHERE student_id = ? ORDER BY question_id, graded_at, response_id`; `SELECT * FROM regrades WHERE student_id = ? ORDER BY regraded_at`; `SELECT * FROM assignment_submissions WHERE student_id = ?`; `SELECT * FROM assessments ORDER BY due_at`. All connections are read-only.

Rules: subtract 10% of possible points per started late day, capped at 50%; floor at zero (ASSUMED). Future Quiz 6 and HW4 are excluded for every student. Missing due work counts zero; a submitted item with any ungraded question is excluded. Drop the lowest counting quiz after penalties, tie by due date.

A displayed raw sum below is evidence, not an engine subtotal. Manually entered category totals are checked separately.

## s1004

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000016 (quiz1_q1)=2; r000017 (quiz1_q2)=0; r000018 (quiz1_q3)=2; r000019 (quiz1_q4)=2; r000020 (quiz1_q5)=2 | 10 | 2026-09-10 00:30:34 | 2026-09-11 23:59:00 |
| hw1 | sub00259=69 | 100 | 2026-09-16 06:48:47 | 2026-09-18 23:59:00 |
| quiz2 | r000322 (quiz2_q1)=2; r000323 (quiz2_q2)=0; r000324 (quiz2_q3)=2; r000325 (quiz2_q4)=2; r000326 (quiz2_q5)=2 | 10 | 2026-09-25 11:38:05 | 2026-09-25 23:59:00 |
| quiz3 | r000572 (quiz3_q1)=2; r000573 (quiz3_q2)=2; r000574 (quiz3_q3)=2; r000575 (quiz3_q4)=2; r000576 (quiz3_q5)=2 | 10 | 2026-10-13 02:34:47 | 2026-10-09 23:59:00 |
| hw2 | sub00815=64 | 100 | 2026-10-17 06:44:25 | 2026-10-16 23:59:00 |
| midterm | r000890 (midterm_q1)=0; r000899 (midterm_q10)=5; r000891 (midterm_q2)=5; r000892 (midterm_q3)=5; r000893 (midterm_q4)=5; r000894 (midterm_q5)=5; r000895 (midterm_q6)=0; r000896 (midterm_q7)=4; r001877 (midterm_q7)=5; r000897 (midterm_q8)=4; r000898 (midterm_q9)=3 | 50 | 2026-10-22 16:37:03 | 2026-10-23 23:59:00 |
| quiz4 | r001355 (quiz4_q1)=2; r001356 (quiz4_q2)=0; r001357 (quiz4_q3)=2; r001358 (quiz4_q4)=2; r001359 (quiz4_q5)=2 | 10 | 2026-10-30 20:08:46 | 2026-10-30 23:59:00 |
| hw3 | sub01588=80 | 100 | 2026-11-04 14:23:55 | 2026-11-06 23:59:00 |
| quiz5 | r001647 (quiz5_q1)=2; r001648 (quiz5_q2)=0; r001649 (quiz5_q3)=2; r001650 (quiz5_q4)=2; r001651 (quiz5_q5)=2 | 10 | 2026-11-11 16:53:28 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: rg006 midterm_q7: 4 -> 5 at 2026-11-04 14:30:00.

Quiz raw totals 8,8,10,8,8. Quiz 3 is four started days late: 10 - 4 = 6, dropped; 8+8+8+8=32/40. HW2 is one day late: 64-10=54; 69+54+80=203/300. Midterm latest question totals: 0+5+5+5+5+0+5+4+3+5=37/50. All categories count; no rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 32/40 | 80.00000000 | 3/10 | 24.00000000 |
| assignment | 203/300 | 67.66666667 | 2/5 | 27.06666667 |
| midterm | 37/50 | 74.00000000 | 3/10 | 22.20000000 |

Hand result: 73.27; engine: 73.27; difference: 0.00 pp. Exact fraction before final rounding: 1099/15. Weight denominator: 1.

## s1007

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000031 (quiz1_q1)=2; r000032 (quiz1_q2)=2; r000033 (quiz1_q3)=2; r000034 (quiz1_q4)=2; r000035 (quiz1_q5)=2 | 10 | 2026-09-10 22:11:12 | 2026-09-11 23:59:00 |
| hw1 | sub00262=100 | 100 | 2026-09-18 22:08:39 | 2026-09-18 23:59:00 |
| quiz2 | r000337 (quiz2_q1)=2; r000338 (quiz2_q2)=2; r000339 (quiz2_q3)=2; r000340 (quiz2_q4)=0; r000341 (quiz2_q5)=2 | 10 | 2026-09-24 16:32:14 | 2026-09-25 23:59:00 |
| quiz3 | r000587 (quiz3_q1)=0; r000588 (quiz3_q2)=2; r000589 (quiz3_q3)=2; r000590 (quiz3_q4)=0; r000591 (quiz3_q5)=2 | 10 | 2026-10-07 11:18:16 | 2026-10-09 23:59:00 |
| hw2 | sub00818=81 | 100 | 2026-10-15 10:30:41 | 2026-10-16 23:59:00 |
| midterm | r000920 (midterm_q1)=5; r000929 (midterm_q10)=4; r000921 (midterm_q2)=5; r000922 (midterm_q3)=5; r000923 (midterm_q4)=5; r000924 (midterm_q5)=5; r000925 (midterm_q6)=0; r000926 (midterm_q7)=5; r000927 (midterm_q8)=4; r000928 (midterm_q9)=5 | 50 | 2026-10-21 20:34:52 | 2026-10-23 23:59:00 |
| quiz4 | r001370 (quiz4_q1)=2; r001371 (quiz4_q2)=2; r001372 (quiz4_q3)=0; r001373 (quiz4_q4)=2; r001374 (quiz4_q5)=2 | 10 | 2026-10-30 01:40:35 | 2026-10-30 23:59:00 |
| hw3 | sub01590=100 | 100 | 2026-11-04 02:42:22 | 2026-11-06 23:59:00 |
| quiz5 | r001662 (quiz5_q1)=2; r001663 (quiz5_q2)=0; r001664 (quiz5_q3)=0; r001665 (quiz5_q4)=2; r001666 (quiz5_q5)=2 | 10 | 2026-11-12 10:50:08 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quizzes 10,8,6,8,6; drop Quiz 3 by earliest due tie: 10+8+8+6=32/40. Assignments 100+81+100=281/300. Midterm 5+5+5+5+5+0+5+4+5+4=43/50. No late deductions or rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 32/40 | 80.00000000 | 3/10 | 24.00000000 |
| assignment | 281/300 | 93.66666667 | 2/5 | 37.46666667 |
| midterm | 43/50 | 86.00000000 | 3/10 | 25.80000000 |

Hand result: 87.27; engine: 87.27; difference: 0.00 pp. Exact fraction before final rounding: 1309/15. Weight denominator: 1.

## s1012

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000056 (quiz1_q1)=2; r000057 (quiz1_q2)=0; r000058 (quiz1_q3)=0; r000059 (quiz1_q4)=2; r000060 (quiz1_q5)=2 | 10 | 2026-09-11 01:37:31 | 2026-09-11 23:59:00 |
| hw1 | sub00267=76 | 100 | 2026-09-17 14:44:12 | 2026-09-18 23:59:00 |
| quiz2 | r000362 (quiz2_q1)=2; r000363 (quiz2_q2)=0; r000364 (quiz2_q3)=2; r000365 (quiz2_q4)=2; r000366 (quiz2_q5)=2 | 10 | 2026-09-25 07:32:29 | 2026-09-25 23:59:00 |
| quiz3 | r000612 (quiz3_q1)=2; r000613 (quiz3_q2)=0; r000614 (quiz3_q3)=2; r000615 (quiz3_q4)=0; r000616 (quiz3_q5)=2 | 10 | 2026-10-08 10:38:02 | 2026-10-09 23:59:00 |
| hw2 | sub00823=69 | 100 | 2026-10-15 00:00:15 | 2026-10-16 23:59:00 |
| midterm | r000970 (midterm_q1)=5; r000979 (midterm_q10)=5; r000971 (midterm_q2)=5; r000972 (midterm_q3)=5; r000973 (midterm_q4)=5; r000974 (midterm_q5)=5; r000975 (midterm_q6)=0; r000976 (midterm_q7)=3; r000977 (midterm_q8)=5; r000978 (midterm_q9)=None | 50 | 2026-10-21 22:38:42 | 2026-10-23 23:59:00 |
| quiz4 | r001395 (quiz4_q1)=2; r001396 (quiz4_q2)=2; r001397 (quiz4_q3)=2; r001398 (quiz4_q4)=2; r001399 (quiz4_q5)=2 | 10 | 2026-10-29 01:59:03 | 2026-10-30 23:59:00 |
| hw3 | sub01595=68 | 100 | 2026-11-05 05:16:33 | 2026-11-06 23:59:00 |
| quiz5 | no rows | 10 | none | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quizzes 6,8,6,10,missing zero; drop Quiz 5: 6+8+6+10=30/40. Assignments 76+69+68=213/300. Midterm q9 has no score: whole midterm excluded. No penalties. Remaining weights 0.30+0.40=0.70, giving 3/7 and 4/7.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 30/40 | 75.00000000 | 3/7 | 32.14285714 |
| assignment | 213/300 | 71.00000000 | 4/7 | 40.57142857 |
| midterm | 0/0 | 0.00000000 | 0 | 0.00000000 |

Hand result: 72.71; engine: 72.71; difference: 0.00 pp. Exact fraction before final rounding: 509/7. Weight denominator: 7/10.

## s1018

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000086 (quiz1_q1)=2; r000087 (quiz1_q2)=2; r000088 (quiz1_q3)=2; r000089 (quiz1_q4)=2; r000090 (quiz1_q5)=2 | 10 | 2026-09-09 12:49:50 | 2026-09-11 23:59:00 |
| hw1 | sub00273=70 | 100 | 2026-09-18 07:40:57 | 2026-09-18 23:59:00 |
| quiz2 | r000392 (quiz2_q1)=2; r000393 (quiz2_q2)=2; r000394 (quiz2_q3)=0; r000395 (quiz2_q4)=2; r000396 (quiz2_q5)=2 | 10 | 2026-09-25 21:44:39 | 2026-09-25 23:59:00 |
| quiz3 | r000642 (quiz3_q1)=2; r000643 (quiz3_q2)=0; r000644 (quiz3_q3)=0; r000645 (quiz3_q4)=0; r000646 (quiz3_q5)=2 | 10 | 2026-10-08 05:43:13 | 2026-10-09 23:59:00 |
| hw2 | sub00828=52 | 100 | 2026-10-14 03:44:14 | 2026-10-16 23:59:00 |
| midterm | r001030 (midterm_q1)=0; r001039 (midterm_q10)=1; r001031 (midterm_q2)=5; r001032 (midterm_q3)=0; r001033 (midterm_q4)=0; r001034 (midterm_q5)=0; r001035 (midterm_q6)=0; r001036 (midterm_q7)=5; r001037 (midterm_q8)=4; r001038 (midterm_q9)=0 | 50 | 2026-10-23 18:43:28 | 2026-10-23 23:59:00 |
| quiz4 | r001425 (quiz4_q1)=0; r001426 (quiz4_q2)=0; r001427 (quiz4_q3)=0; r001428 (quiz4_q4)=2; r001429 (quiz4_q5)=0 | 10 | 2026-10-28 13:49:23 | 2026-10-30 23:59:00 |
| hw3 | sub01601=None | 100 | 2026-11-05 13:29:18 | 2026-11-06 23:59:00 |
| quiz5 | r001712 (quiz5_q1)=0; r001713 (quiz5_q2)=0; r001714 (quiz5_q3)=0; r001715 (quiz5_q4)=2; r001716 (quiz5_q5)=2 | 10 | 2026-11-13 08:12:15 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quizzes 10,8,4,2,4; drop Quiz 4: 10+8+4+4=26/40. Assignments 70+52=122/200; HW3 pending excluded. Midterm 0+5+0+0+0+0+5+4+0+1=15/50. No penalties; all categories remain present, so no rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 26/40 | 65.00000000 | 3/10 | 19.50000000 |
| assignment | 122/200 | 61.00000000 | 2/5 | 24.40000000 |
| midterm | 15/50 | 30.00000000 | 3/10 | 9.00000000 |

Hand result: 52.90; engine: 52.90; difference: 0.00 pp. Exact fraction before final rounding: 529/10. Weight denominator: 1.

## s1005

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000021 (quiz1_q1)=2; r000022 (quiz1_q2)=2; r000023 (quiz1_q3)=2; r000024 (quiz1_q4)=2; r000025 (quiz1_q5)=2 | 10 | 2026-09-11 14:09:25 | 2026-09-11 23:59:00 |
| hw1 | sub00260=91 | 100 | 2026-09-16 10:08:00 | 2026-09-18 23:59:00 |
| quiz2 | r000327 (quiz2_q1)=2; r000328 (quiz2_q2)=2; r000329 (quiz2_q3)=2; r000330 (quiz2_q4)=2; r000331 (quiz2_q5)=2 | 10 | 2026-09-23 15:18:07 | 2026-09-25 23:59:00 |
| quiz3 | r000577 (quiz3_q1)=2; r000578 (quiz3_q2)=2; r000579 (quiz3_q3)=2; r000580 (quiz3_q4)=0; r000581 (quiz3_q5)=2 | 10 | 2026-10-08 04:52:48 | 2026-10-09 23:59:00 |
| hw2 | sub00816=80 | 100 | 2026-10-15 05:09:28 | 2026-10-16 23:59:00 |
| midterm | r000900 (midterm_q1)=5; r000909 (midterm_q10)=4; r000901 (midterm_q2)=5; r000902 (midterm_q3)=5; r000903 (midterm_q4)=5; r000904 (midterm_q5)=5; r000905 (midterm_q6)=5; r000906 (midterm_q7)=4; r000907 (midterm_q8)=5; r000908 (midterm_q9)=3 | 50 | 2026-10-22 11:54:22 | 2026-10-23 23:59:00 |
| quiz4 | r001360 (quiz4_q1)=2; r001361 (quiz4_q2)=2; r001362 (quiz4_q3)=2; r001363 (quiz4_q4)=2; r001364 (quiz4_q5)=2 | 10 | 2026-10-29 06:34:52 | 2026-10-30 23:59:00 |
| hw3 | no rows | 100 | none | 2026-11-06 23:59:00 |
| quiz5 | r001652 (quiz5_q1)=2; r001653 (quiz5_q2)=2; r001654 (quiz5_q3)=2; r001655 (quiz5_q4)=2; r001656 (quiz5_q5)=2 | 10 | 2026-11-11 14:42:38 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quizzes 10,10,8,10,10; drop Quiz 3: 40/40. Assignments 91+80+0=171/300 including missing HW3. Midterm 5+5+5+5+5+5+4+5+3+4=46/50. No penalties or rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 40/40 | 100.00000000 | 3/10 | 30.00000000 |
| assignment | 171/300 | 57.00000000 | 2/5 | 22.80000000 |
| midterm | 46/50 | 92.00000000 | 3/10 | 27.60000000 |

Hand result: 80.40; engine: 80.40; difference: 0.00 pp. Exact fraction before final rounding: 402/5. Weight denominator: 1.

## s1013

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000061 (quiz1_q1)=2; r000062 (quiz1_q2)=2; r000063 (quiz1_q3)=2; r000064 (quiz1_q4)=2; r000065 (quiz1_q5)=2 | 10 | 2026-09-12 08:00:33 | 2026-09-11 23:59:00 |
| hw1 | sub00268=84 | 100 | 2026-09-18 19:28:18 | 2026-09-18 23:59:00 |
| quiz2 | r000367 (quiz2_q1)=2; r000368 (quiz2_q2)=2; r000369 (quiz2_q3)=2; r000370 (quiz2_q4)=2; r000371 (quiz2_q5)=2 | 10 | 2026-09-23 05:27:46 | 2026-09-25 23:59:00 |
| quiz3 | r000617 (quiz3_q1)=2; r000618 (quiz3_q2)=2; r000619 (quiz3_q3)=2; r000620 (quiz3_q4)=0; r000621 (quiz3_q5)=2 | 10 | 2026-10-09 06:17:16 | 2026-10-09 23:59:00 |
| hw2 | no rows | 100 | none | 2026-10-16 23:59:00 |
| midterm | r000980 (midterm_q1)=5; r000989 (midterm_q10)=4; r000981 (midterm_q2)=5; r000982 (midterm_q3)=5; r000983 (midterm_q4)=5; r000984 (midterm_q5)=5; r000985 (midterm_q6)=5; r000986 (midterm_q7)=5; r000987 (midterm_q8)=4; r001874 (midterm_q8)=5; r000988 (midterm_q9)=5 | 50 | 2026-10-21 23:04:59 | 2026-10-23 23:59:00 |
| quiz4 | r001400 (quiz4_q1)=2; r001401 (quiz4_q2)=2; r001402 (quiz4_q3)=2; r001403 (quiz4_q4)=2; r001404 (quiz4_q5)=2 | 10 | 2026-10-30 01:51:42 | 2026-10-30 23:59:00 |
| hw3 | sub01596=None | 100 | 2026-11-05 02:16:43 | 2026-11-06 23:59:00 |
| quiz5 | r001687 (quiz5_q1)=2; r001688 (quiz5_q2)=2; r001689 (quiz5_q3)=0; r001690 (quiz5_q4)=0; r001691 (quiz5_q5)=0 | 10 | 2026-11-13 01:09:08 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: rg003 midterm_q8: 4 -> 5 at 2026-11-03 16:00:00.

Quiz 1: 10-1=9 for one started late day. Quiz totals 9,10,8,10,4; drop Quiz 5: 9+10+8+10=37/40. Assignments 84+0=84/200: HW2 missing zero, HW3 pending excluded. Midterm 5+5+5+5+5+5+5+5+5+4=49/50 after q8 regrade. No category rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 37/40 | 92.50000000 | 3/10 | 27.75000000 |
| assignment | 84/200 | 42.00000000 | 2/5 | 16.80000000 |
| midterm | 49/50 | 98.00000000 | 3/10 | 29.40000000 |

Hand result: 73.95; engine: 73.95; difference: 0.00 pp. Exact fraction before final rounding: 1479/20. Weight denominator: 1.

## s1020

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000096 (quiz1_q1)=2; r000097 (quiz1_q2)=2; r000098 (quiz1_q3)=2; r000099 (quiz1_q4)=2; r000100 (quiz1_q5)=2 | 10 | 2026-09-10 07:51:45 | 2026-09-11 23:59:00 |
| hw1 | no rows | 100 | none | 2026-09-18 23:59:00 |
| quiz2 | r000402 (quiz2_q1)=2; r000403 (quiz2_q2)=2; r000404 (quiz2_q3)=0; r000405 (quiz2_q4)=2; r000406 (quiz2_q5)=2 | 10 | 2026-09-23 21:43:23 | 2026-09-25 23:59:00 |
| quiz3 | r000652 (quiz3_q1)=2; r000653 (quiz3_q2)=2; r000654 (quiz3_q3)=2; r000655 (quiz3_q4)=0; r000656 (quiz3_q5)=2 | 10 | 2026-10-08 17:31:52 | 2026-10-09 23:59:00 |
| hw2 | sub00830=100 | 100 | 2026-10-15 22:58:27 | 2026-10-16 23:59:00 |
| midterm | r001050 (midterm_q1)=5; r001059 (midterm_q10)=3; r001051 (midterm_q2)=5; r001052 (midterm_q3)=5; r001053 (midterm_q4)=5; r001054 (midterm_q5)=0; r001055 (midterm_q6)=0; r001056 (midterm_q7)=5; r001057 (midterm_q8)=5; r001058 (midterm_q9)=3 | 50 | 2026-10-21 23:08:32 | 2026-10-23 23:59:00 |
| quiz4 | r001435 (quiz4_q1)=2; r001436 (quiz4_q2)=2; r001437 (quiz4_q3)=2; r001438 (quiz4_q4)=2; r001439 (quiz4_q5)=2 | 10 | 2026-10-31 08:42:56 | 2026-10-30 23:59:00 |
| hw3 | sub01603=100 | 100 | 2026-11-06 00:53:22 | 2026-11-06 23:59:00 |
| quiz5 | r001722 (quiz5_q1)=2; r001723 (quiz5_q2)=0; r001724 (quiz5_q3)=2; r001725 (quiz5_q4)=2; r001726 (quiz5_q5)=2 | 10 | 2026-11-11 05:33:03 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quiz 4: 10-1=9 for one started late day. Quiz totals 10,8,8,9,8; earliest tied lowest Quiz 2 drops: 10+8+9+8=35/40. Assignments missing HW1 zero+100+100=200/300. Midterm 5+5+5+5+0+0+5+5+3+3=36/50. No rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 35/40 | 87.50000000 | 3/10 | 26.25000000 |
| assignment | 200/300 | 66.66666667 | 2/5 | 26.66666667 |
| midterm | 36/50 | 72.00000000 | 3/10 | 21.60000000 |

Hand result: 74.52; engine: 74.52; difference: 0.00 pp. Exact fraction before final rounding: 4471/60. Weight denominator: 1.

## s1022

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000106 (quiz1_q1)=2; r000107 (quiz1_q2)=2; r000108 (quiz1_q3)=2; r000109 (quiz1_q4)=2; r000110 (quiz1_q5)=2 | 10 | 2026-09-11 19:35:26 | 2026-09-11 23:59:00 |
| hw1 | sub00276=71 | 100 | 2026-09-18 00:29:01 | 2026-09-18 23:59:00 |
| quiz2 | r000412 (quiz2_q1)=2; r000413 (quiz2_q2)=2; r000414 (quiz2_q3)=0; r000415 (quiz2_q4)=2; r000416 (quiz2_q5)=2 | 10 | 2026-09-25 07:38:48 | 2026-09-25 23:59:00 |
| quiz3 | r000662 (quiz3_q1)=0; r000663 (quiz3_q2)=2; r000664 (quiz3_q3)=0; r000665 (quiz3_q4)=0; r000666 (quiz3_q5)=2 | 10 | 2026-10-07 09:54:34 | 2026-10-09 23:59:00 |
| hw2 | sub00832=64 | 100 | 2026-10-17 04:20:43 | 2026-10-16 23:59:00 |
| midterm | r001070 (midterm_q1)=5; r001079 (midterm_q10)=4; r001071 (midterm_q2)=5; r001072 (midterm_q3)=5; r001073 (midterm_q4)=0; r001074 (midterm_q5)=5; r001075 (midterm_q6)=5; r001076 (midterm_q7)=3; r001077 (midterm_q8)=4; r001078 (midterm_q9)=4 | 50 | 2026-10-21 12:12:59 | 2026-10-23 23:59:00 |
| quiz4 | r001445 (quiz4_q1)=2; r001446 (quiz4_q2)=0; r001447 (quiz4_q3)=2; r001448 (quiz4_q4)=2; r001449 (quiz4_q5)=2 | 10 | 2026-10-29 09:50:06 | 2026-10-30 23:59:00 |
| hw3 | no rows | 100 | none | 2026-11-06 23:59:00 |
| quiz5 | r001732 (quiz5_q1)=0; r001733 (quiz5_q2)=2; r001734 (quiz5_q3)=0; r001735 (quiz5_q4)=2; r001736 (quiz5_q5)=0 | 10 | 2026-11-12 04:40:55 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quiz totals 10,8,4,8,4; drop Quiz 3: 10+8+8+4=30/40. HW2 is one started day late: 64-10=54; HW3 missing: 71+54+0=125/300. Midterm 5+5+5+0+5+5+3+4+4+4=40/50. No rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 30/40 | 75.00000000 | 3/10 | 22.50000000 |
| assignment | 125/300 | 41.66666667 | 2/5 | 16.66666667 |
| midterm | 40/50 | 80.00000000 | 3/10 | 24.00000000 |

Hand result: 63.17; engine: 63.17; difference: 0.00 pp. Exact fraction before final rounding: 379/6. Weight denominator: 1.

## s1011

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000051 (quiz1_q1)=2; r000052 (quiz1_q2)=2; r000053 (quiz1_q3)=2; r000054 (quiz1_q4)=2; r000055 (quiz1_q5)=2 | 10 | 2026-09-10 13:47:12 | 2026-09-11 23:59:00 |
| hw1 | sub00266=92 | 100 | 2026-09-16 09:22:27 | 2026-09-18 23:59:00 |
| quiz2 | r000357 (quiz2_q1)=0; r000358 (quiz2_q2)=2; r000359 (quiz2_q3)=2; r000360 (quiz2_q4)=2; r000361 (quiz2_q5)=2 | 10 | 2026-09-23 14:17:29 | 2026-09-25 23:59:00 |
| quiz3 | r000607 (quiz3_q1)=2; r000608 (quiz3_q2)=2; r000609 (quiz3_q3)=2; r000610 (quiz3_q4)=0; r000611 (quiz3_q5)=2 | 10 | 2026-10-07 12:21:26 | 2026-10-09 23:59:00 |
| hw2 | sub00822=100 | 100 | 2026-10-15 20:27:50 | 2026-10-16 23:59:00 |
| midterm | r000960 (midterm_q1)=5; r000969 (midterm_q10)=5; r000961 (midterm_q2)=5; r000962 (midterm_q3)=5; r000963 (midterm_q4)=5; r000964 (midterm_q5)=5; r000965 (midterm_q6)=5; r000966 (midterm_q7)=4; r000967 (midterm_q8)=3; r000968 (midterm_q9)=1; r001876 (midterm_q9)=2 | 50 | 2026-10-21 22:11:59 | 2026-10-23 23:59:00 |
| quiz4 | r001390 (quiz4_q1)=0; r001391 (quiz4_q2)=2; r001392 (quiz4_q3)=2; r001393 (quiz4_q4)=2; r001394 (quiz4_q5)=2 | 10 | 2026-10-29 10:59:19 | 2026-10-30 23:59:00 |
| hw3 | sub01594=91 | 100 | 2026-11-04 22:12:34 | 2026-11-06 23:59:00 |
| quiz5 | r001682 (quiz5_q1)=0; r001683 (quiz5_q2)=2; r001684 (quiz5_q3)=0; r001685 (quiz5_q4)=2; r001686 (quiz5_q5)=2 | 10 | 2026-11-11 08:44:29 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: rg005 midterm_q9: 1 -> 2 at 2026-11-03 16:00:00.

Quiz totals 10,8,8,8,6; drop Quiz 5: 34/40. Assignments 92+100+91=283/300. Midterm 5+5+5+5+5+5+4+3+2+5=44/50 after q9 regrade. No penalties or rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 34/40 | 85.00000000 | 3/10 | 25.50000000 |
| assignment | 283/300 | 94.33333333 | 2/5 | 37.73333333 |
| midterm | 44/50 | 88.00000000 | 3/10 | 26.40000000 |

Hand result: 89.63; engine: 89.63; difference: 0.00 pp. Exact fraction before final rounding: 2689/30. Weight denominator: 1.

## s1002

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000006 (quiz1_q1)=2; r000007 (quiz1_q2)=2; r000008 (quiz1_q3)=2; r000009 (quiz1_q4)=2; r000010 (quiz1_q5)=2 | 10 | 2026-09-11 12:56:40 | 2026-09-11 23:59:00 |
| hw1 | sub00257=89 | 100 | 2026-09-17 16:05:57 | 2026-09-18 23:59:00 |
| quiz2 | r000312 (quiz2_q1)=2; r000313 (quiz2_q2)=0; r000314 (quiz2_q3)=2; r000315 (quiz2_q4)=0; r000316 (quiz2_q5)=2 | 10 | 2026-09-24 20:45:34 | 2026-09-25 23:59:00 |
| quiz3 | r000562 (quiz3_q1)=2; r000563 (quiz3_q2)=0; r000564 (quiz3_q3)=2; r000565 (quiz3_q4)=0; r000566 (quiz3_q5)=2 | 10 | 2026-10-07 15:56:17 | 2026-10-09 23:59:00 |
| hw2 | sub00813=82 | 100 | 2026-10-17 02:47:06 | 2026-10-16 23:59:00 |
| midterm | r000870 (midterm_q1)=5; r000879 (midterm_q10)=3; r000871 (midterm_q2)=5; r000872 (midterm_q3)=5; r000873 (midterm_q4)=0; r000874 (midterm_q5)=0; r000875 (midterm_q6)=5; r000876 (midterm_q7)=3; r000877 (midterm_q8)=4; r000878 (midterm_q9)=1 | 50 | 2026-10-21 17:31:15 | 2026-10-23 23:59:00 |
| quiz4 | r001345 (quiz4_q1)=2; r001346 (quiz4_q2)=2; r001347 (quiz4_q3)=2; r001348 (quiz4_q4)=2; r001349 (quiz4_q5)=2 | 10 | 2026-10-28 02:03:14 | 2026-10-30 23:59:00 |
| hw3 | sub01586=86 | 100 | 2026-11-05 05:58:30 | 2026-11-06 23:59:00 |
| quiz5 | r001637 (quiz5_q1)=2; r001638 (quiz5_q2)=2; r001639 (quiz5_q3)=0; r001640 (quiz5_q4)=2; r001641 (quiz5_q5)=2 | 10 | 2026-11-12 11:55:56 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quiz totals 10,6,6,10,8; drop Quiz 2 by earliest due tie: 10+6+10+8=34/40. HW2 is one started day late: 82-10=72; 89+72+86=247/300. Midterm 5+5+5+0+0+5+3+4+1+3=31/50. No rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 34/40 | 85.00000000 | 3/10 | 25.50000000 |
| assignment | 247/300 | 82.33333333 | 2/5 | 32.93333333 |
| midterm | 31/50 | 62.00000000 | 3/10 | 18.60000000 |

Hand result: 77.03; engine: 77.03; difference: 0.00 pp. Exact fraction before final rounding: 2311/30. Weight denominator: 1.

## s1026

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000126 (quiz1_q1)=2; r000127 (quiz1_q2)=2; r000128 (quiz1_q3)=2; r000129 (quiz1_q4)=2; r000130 (quiz1_q5)=2 | 10 | 2026-09-09 18:13:06 | 2026-09-11 23:59:00 |
| hw1 | sub00280=94 | 100 | 2026-09-17 00:22:41 | 2026-09-18 23:59:00 |
| quiz2 | no rows | 10 | none | 2026-09-25 23:59:00 |
| quiz3 | r000682 (quiz3_q1)=2; r000683 (quiz3_q2)=2; r000684 (quiz3_q3)=2; r000685 (quiz3_q4)=0; r000686 (quiz3_q5)=2 | 10 | 2026-10-07 17:02:54 | 2026-10-09 23:59:00 |
| hw2 | sub00836=83 | 100 | 2026-10-14 17:47:43 | 2026-10-16 23:59:00 |
| midterm | r001110 (midterm_q1)=5; r001119 (midterm_q10)=5; r001111 (midterm_q2)=5; r001112 (midterm_q3)=5; r001113 (midterm_q4)=5; r001114 (midterm_q5)=5; r001115 (midterm_q6)=5; r001116 (midterm_q7)=5; r001117 (midterm_q8)=4; r001118 (midterm_q9)=3 | 50 | 2026-10-21 21:53:15 | 2026-10-23 23:59:00 |
| quiz4 | r001465 (quiz4_q1)=2; r001466 (quiz4_q2)=2; r001467 (quiz4_q3)=2; r001468 (quiz4_q4)=2; r001469 (quiz4_q5)=2 | 10 | 2026-10-28 09:22:12 | 2026-10-30 23:59:00 |
| hw3 | sub01608=82 | 100 | 2026-11-06 12:41:43 | 2026-11-06 23:59:00 |
| quiz5 | r001752 (quiz5_q1)=0; r001753 (quiz5_q2)=2; r001754 (quiz5_q3)=2; r001755 (quiz5_q4)=0; r001756 (quiz5_q5)=2 | 10 | 2026-11-13 18:00:41 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quizzes 10,missing zero,8,10,6; drop missing Quiz 2: 10+8+10+6=34/40. Assignments 94+83+82=259/300. Midterm 5+5+5+5+5+5+5+4+3+5=47/50. No penalties or rescale.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 34/40 | 85.00000000 | 3/10 | 25.50000000 |
| assignment | 259/300 | 86.33333333 | 2/5 | 34.53333333 |
| midterm | 47/50 | 94.00000000 | 3/10 | 28.20000000 |

Hand result: 88.23; engine: 88.23; difference: 0.00 pp. Exact fraction before final rounding: 2647/30. Weight denominator: 1.

## s1001

| Item | Source rows and raw scores | Possible | Submission UTC | Due UTC |
|---|---|---:|---|---|
| quiz1 | r000001 (quiz1_q1)=2; r000002 (quiz1_q2)=2; r000003 (quiz1_q3)=2; r000004 (quiz1_q4)=2; r000005 (quiz1_q5)=2 | 10 | 2026-09-11 21:06:46 | 2026-09-11 23:59:00 |
| hw1 | sub00256=85 | 100 | 2026-09-18 18:08:54 | 2026-09-18 23:59:00 |
| quiz2 | r000307 (quiz2_q1)=2; r000308 (quiz2_q2)=2; r000309 (quiz2_q3)=2; r000310 (quiz2_q4)=2; r000311 (quiz2_q5)=2 | 10 | 2026-09-24 07:35:51 | 2026-09-25 23:59:00 |
| quiz3 | r000557 (quiz3_q1)=2; r000558 (quiz3_q2)=2; r000559 (quiz3_q3)=2; r000560 (quiz3_q4)=0; r000561 (quiz3_q5)=2 | 10 | 2026-10-08 20:06:00 | 2026-10-09 23:59:00 |
| hw2 | sub00812=96 | 100 | 2026-10-14 14:57:22 | 2026-10-16 23:59:00 |
| midterm | r000860 (midterm_q1)=5; r000869 (midterm_q10)=5; r000861 (midterm_q2)=5; r000862 (midterm_q3)=5; r000863 (midterm_q4)=5; r000864 (midterm_q5)=5; r000865 (midterm_q6)=5; r000866 (midterm_q7)=5; r000867 (midterm_q8)=4; r000868 (midterm_q9)=None | 50 | 2026-10-22 00:22:47 | 2026-10-23 23:59:00 |
| quiz4 | r001340 (quiz4_q1)=2; r001341 (quiz4_q2)=2; r001342 (quiz4_q3)=0; r001343 (quiz4_q4)=2; r001344 (quiz4_q5)=2 | 10 | 2026-10-29 18:30:05 | 2026-10-30 23:59:00 |
| hw3 | sub01585=91 | 100 | 2026-11-05 00:51:52 | 2026-11-06 23:59:00 |
| quiz5 | r001632 (quiz5_q1)=2; r001633 (quiz5_q2)=0; r001634 (quiz5_q3)=2; r001635 (quiz5_q4)=2; r001636 (quiz5_q5)=0 | 10 | 2026-11-12 13:16:33 | 2026-11-13 23:59:00 |
| quiz6 | no rows | 10 | none | 2026-11-27 23:59:00 |
| hw4 | no rows | 100 | none | 2026-12-04 23:59:00 |

Regrades: none.

Quiz totals 10,10,8,8,6; drop Quiz 5: 36/40. Assignments 85+96+91=272/300. Midterm q9 ungraded: exclude whole midterm. No penalties. Weights become 3/7 and 4/7.

| Category | Hand earned/possible | Category percent | Effective weight | Contribution pp |
|---|---|---:|---|---:|
| quiz | 36/40 | 90.00000000 | 3/7 | 38.57142857 |
| assignment | 272/300 | 90.66666667 | 4/7 | 51.80952381 |
| midterm | 0/0 | 0.00000000 | 0 | 0.00000000 |

Hand result: 90.38; engine: 90.38; difference: 0.00 pp. Exact fraction before final rounding: 1898/21. Weight denominator: 7/10.

Checked: 12 distinct students. Exact published-grade matches: 12. Differences: 0.
