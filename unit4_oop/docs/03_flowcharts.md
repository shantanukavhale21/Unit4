# Flowcharts – Unit 4

## 1. Add student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, name, department, level/]
    B --> C{Roll already in system?}
    C -- Yes --> E[/DuplicateRecordError/]
    C -- No --> D{Level UG or PG?}
    D -- UG --> F[Create UndergraduateStudent]
    D -- PG --> G[Create PostgraduateStudent]
    F --> H[Store in AcademicSystem]
    G --> H
    H --> I[/Confirm/]
    E --> Z([Menu])
    I --> Z
```

## 2. Search student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll or name/]
    B --> C{Input all digits?}
    C -- Yes --> D{Roll exists?}
    D -- No --> X[/RecordNotFoundError/]
    D -- Yes --> R[/Show student/]
    C -- No --> E[Case-insensitive partial name match]
    E --> F{Any matches?}
    F -- Yes --> R
    F -- No --> N[/No matches/]
    X --> Z([Menu])
    R --> Z
    N --> Z
```

## 3. Calculate grades
```mermaid
flowchart TD
    A([Start]) --> B[Student.average = sum of marks / count]
    B --> C[Read this student's grade_scale]
    C --> D{avg >= next cut-off?}
    D -- Yes --> E[Return that letter]
    D -- No, scale left --> D
    D -- No, scale exhausted --> F[Return F]
    E --> Z([End])
    F --> Z
```
Because `grade_scale` is overridden by `PostgraduateStudent`, the same flow gives different results per student type (polymorphism).

## 4. Attendance tracking
```mermaid
flowchart TD
    A([Start]) --> B[/Roll, present y/n/]
    B --> C{Student exists?}
    C -- No --> X[/RecordNotFoundError/] --> Z([Menu])
    C -- Yes --> D[total = total + 1]
    D --> E{Present?}
    E -- Yes --> F[attended = attended + 1]
    E -- No --> G[attended unchanged]
    F --> H[percentage = attended / total x 100]
    G --> H
    H --> Z
```
