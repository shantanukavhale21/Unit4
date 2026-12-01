# UML Class Diagram and Object Relationships – Unit 4

## Class diagram
```mermaid
classDiagram
    class Person {
        <<abstract>>
        -str _name
        +name : str
        +describe()* str
    }
    class Student {
        -int _roll_no
        +str department
        +Examination examination
        +Attendance attendance
        +roll_no : int
        +grade_scale
        +pass_mark
        +average() float
        +grade() str
        +has_passed() bool
        +describe() str
        +display_report() str
    }
    class UndergraduateStudent { +level = UG
        +PASS_MARK = 40 }
    class PostgraduateStudent { +level = PG
        +PASS_MARK = 50 }
    class Subject {
        +str code
        +str name
        +int max_marks
    }
    class Examination {
        -dict _marks
        -dict _subjects
        +enter_marks(subject, marks)
        +marks : dict
        +average() float
        +highest()
        +lowest()
    }
    class Attendance {
        -int _attended
        -int _total
        +record(present)
        +percentage : float
    }
    class Report {
        <<abstract>>
        +generate(source)* str
    }
    class StudentReport
    class ClassReport
    class AttendanceReport
    class AcademicSystem {
        -dict _students
        +add_student()
        +search_student()
        +update_student()
        +delete_student()
        +enter_marks()
        +record_attendance()
        +calculate_average()
        +class_average()
        +display_report()
        +save()
        +load()
    }
    class CSVStorage {
        +save(students)
        +load()
        +export_report(text, name)
    }

    Person <|-- Student
    Student <|-- UndergraduateStudent
    Student <|-- PostgraduateStudent
    Report <|-- StudentReport
    Report <|-- ClassReport
    Report <|-- AttendanceReport
    Student "1" *-- "1" Examination : has
    Student "1" *-- "1" Attendance : has
    Examination "1" o-- "5" Subject : marks for
    AcademicSystem "1" o-- "*" Student : manages
    AcademicSystem ..> CSVStorage : uses
    AcademicSystem ..> Report : generates
```

## Object relationships
| Relationship | Type | Meaning |
|---|---|---|
| Student – Examination, Attendance | Composition | They exist only as part of one student |
| Examination – Subject | Aggregation | Subjects exist independently (shared list) |
| AcademicSystem – Student | Aggregation | The system holds many students |
| UG/PG – Student, Student – Person | Inheritance | "is-a" |
| AcademicSystem – CSVStorage / Report | Dependency | Uses them but does not own them |

## Example object diagram
```mermaid
flowchart LR
    SYS["system : AcademicSystem"] --> S1["s1 : UndergraduateStudent<br/>roll 1, Asha Rao"]
    SYS --> S2["s2 : PostgraduateStudent<br/>roll 2, Bo Lin"]
    S1 --> E1["e1 : Examination<br/>5 marks"]
    S1 --> A1["a1 : Attendance<br/>9/10"]
    S2 --> E2["e2 : Examination"]
    S2 --> A2["a2 : Attendance"]
```
