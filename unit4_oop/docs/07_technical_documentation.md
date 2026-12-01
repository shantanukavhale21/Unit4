# Technical Documentation – Unit 4

## Architecture
Three layers: **Interface** (`main.py`) → **Application** (`AcademicSystem`) → **Domain** (`models.py`) with **Storage** (`CSVStorage`) on the side. Domain classes never print or touch files.

## Class summary
| Class | Responsibility |
|---|---|
| `Person` (ABC) | Validated name, abstract `describe()` |
| `Student` | Roll number, department, owns an `Examination` and `Attendance`; average, grade, pass/fail |
| `UndergraduateStudent` / `PostgraduateStudent` | Override `PASS_MARK` and `GRADE_SCALE` |
| `Subject` | Code, name, maximum marks |
| `Examination` | Validated marks per subject; average/highest/lowest |
| `Attendance` | Attended / total counters and percentage |
| `Report` (ABC) → `StudentReport`, `ClassReport`, `AttendanceReport` | Text rendering of different views |
| `AcademicSystem` | Collection of students, all user-level operations |
| `CSVStorage` | Persistence in three CSV files, report export |

## Grading rules
| | A+ | A | B | C | D | Pass mark |
|---|---|---|---|---|---|---|
| UG | ≥ 90 | ≥ 80 | ≥ 70 | ≥ 60 | ≥ 50 | each subject ≥ 40 |
| PG | ≥ 95 | ≥ 85 | ≥ 75 | ≥ 65 | ≥ 55 | each subject ≥ 50 |

## File formats
`students.csv`: roll_no,name,department,level · `marks.csv`: roll_no,subject,marks · `attendance.csv`: roll_no,attended,total

## Extending
* New student type: subclass `Student`, set `level`, `PASS_MARK`, `GRADE_SCALE`, register in `STUDENT_TYPES`.
* New report: subclass `Report`, implement `generate()`, add a method to `AcademicSystem`.
* New storage (JSON, database): write a class with `save`/`load` and pass it to `AcademicSystem`.
