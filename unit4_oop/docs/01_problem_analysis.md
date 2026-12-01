# Problem Analysis Report – Unit 4

## Problem
The procedural Student Management System keeps data in loosely connected dictionaries and functions. As features grow (marks, attendance, different student types, several report formats) the code becomes harder to change and reuse.

## Information to manage
| Area | Data | Operations |
|---|---|---|
| Student records | roll number, name, department, level | add, search, update, delete |
| Marks | marks per subject (0–100) | enter, average, highest/lowest, grade |
| Attendance | classes attended / held | record each class, percentage |
| Academic reports | student report card, class report, attendance report | generate, export |

## Class identification (nouns → classes)
`Student` (with `Undergraduate`/`Postgraduate`), `Subject`, `Attendance`, `Examination`, `AcademicSystem`; plus supporting `Person`, `Report` and its subclasses, `CSVStorage`.

## Why OOP
Reusable (new student type = a small subclass) · Maintainable (rules live next to the data they protect) · Scalable (new report = new `Report` subclass) · Well-structured (UI, logic and storage are separate).

## Requirements
Functional: student CRUD, marks entry + average + grade, attendance + report, CSV persistence.
Non-functional: invalid input never crashes the program; data survives restart; standard library only.
