# Student Academic Management System – Object-Oriented Version
**Object-Oriented Software Development** (Assignment 6617)

The procedural system from Unit 3 redesigned with classes, inheritance, encapsulation, abstraction and polymorphism. Data is stored in three CSV files (students, marks, attendance).

## Run
```bash
cd unit4_oop
python3 src/main.py            # console application
python3 tests/test_unit4.py    # 20 automated tests
```
Developed and tested on Python 3.12, standard library only.

## Structure
```
unit4_oop/
├── src/
│   ├── models.py      # Subject, Attendance, Examination, Person(ABC), Student,
│   │                  # UndergraduateStudent, PostgraduateStudent, Report(ABC) + 3 reports
│   ├── system.py      # AcademicSystem – coordinates students, marks, attendance, reports
│   ├── storage.py     # CSVStorage – students.csv, marks.csv, attendance.csv
│   ├── exceptions.py  # custom exception hierarchy
│   └── main.py        # console menu
├── data/              # students.csv, marks.csv, attendance.csv
├── reports/           # exported text reports
├── docs/              # design documents
├── tests/test_unit4.py
└── screenshots/sample_run.txt
```

## OOP concepts and where to find them
| Concept | Example |
|---|---|
| Classes / objects / constructors | `Student.__init__`, `Examination`, `Attendance` |
| Encapsulation | `_marks`, `_attended`, `_roll_no` private; read via properties; `Examination.marks` returns a copy |
| Inheritance | `Student(Person)`, `UndergraduateStudent(Student)`, `PostgraduateStudent(Student)` |
| Polymorphism | `grade_scale` and `pass_mark` overridden by UG/PG; `Report.generate()` implemented by three report classes |
| Abstraction | `Person` and `Report` are `abc.ABC` – cannot be instantiated |

## Documentation
`docs/01_problem_analysis.md`, `02_uml_class_diagram.md`, `03_flowcharts.md`, `04_pseudocode.md`, `05_exception_handling_report.md`, `06_testing_report.md`, `07_technical_documentation.md`
