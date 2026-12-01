# Testing Report – Unit 4

`python3 tests/test_unit4.py` → **20 tests, 20 passed.**

| Class of test | Tests | Verified |
|---|---|---|
| Functional | `TestFunctional` (6) | Average 86.6 / grade A / attendance 90 %; PG scale (59.2 → D); topper & class average; update/search/delete; report text; attendance counters |
| OOP concepts | `TestOOPConcepts` (5) | ABCs cannot be instantiated; inheritance; polymorphic grade & pass mark; three report types; encapsulation (marks copy, read-only roll) |
| Exception | `TestExceptions` (5) | Marks −1, 100.5, "abc", None, NaN, unknown subject rejected and old value kept; 0 and 100 accepted; missing/duplicate records; invalid attendance; empty name |
| File | `TestFiles` (4) | Three-file round trip incl. PG type; missing files → empty system; 3 corrupt rows → 3 warnings, valid data intact; report export |

## User testing (manual, `screenshots/sample_run.txt`)
| # | Action | Expected | Result |
|---|---|---|---|
| 1 | Add three students (UG, PG, UG) | Confirmations | ✔ |
| 2 | Add roll 1 again | Duplicate error | ✔ |
| 3 | Enter marks for all three | Averages 86.6 / 59.2 / 93.0 | ✔ |
| 4 | Maths = 150 | Range error | ✔ |
| 5 | Marks for roll 77 | Not-found error | ✔ |
| 6 | Record attendance, report card for roll 1 | 66.67 % (2/3), grade A, PASS | ✔ |
| 7 | Search "chit" | Chitra Nair | ✔ |
| 8 | Menu `abc` | Invalid choice message | ✔ |
| 9 | Save & exit, inspect CSVs | Three files written | ✔ |
