# Pseudocode – Unit 4

## Add student
```
METHOD AcademicSystem.add_student(roll, name, department, level)
    roll ← int(roll)
    IF roll IN students THEN RAISE DuplicateRecordError
    cls ← STUDENT_TYPES[level] OR Student
    students[roll] ← NEW cls(roll, name, department)    // builds Examination + Attendance
    RETURN students[roll]
```

## Search student
```
METHOD AcademicSystem.search_student(roll)
    TRY RETURN students[int(roll)]
    CATCH KeyError, ValueError → RAISE RecordNotFoundError
```

## Enter marks and calculate average
```
METHOD Examination.enter_marks(subject, marks)
    IF subject NOT IN subjects THEN RAISE InvalidMarksError
    value ← float(marks)            // non-numeric → InvalidMarksError
    IF NOT (0 ≤ value ≤ max_marks) THEN RAISE InvalidMarksError
    _marks[subject] ← value

METHOD Examination.average()
    IF _marks empty THEN RETURN 0
    RETURN sum(_marks.values) / len(_marks)
```

## Calculate grades (polymorphic)
```
METHOD Student.grade()
    avg ← average()
    FOR (cutoff, letter) IN self.grade_scale      // UG or PG scale
        IF avg ≥ cutoff THEN RETURN letter
    RETURN "F"
```

## Attendance tracking
```
METHOD Attendance.record(present)
    _total ← _total + 1
    IF present THEN _attended ← _attended + 1

PROPERTY Attendance.percentage
    IF _total = 0 THEN RETURN 0
    RETURN round(100 × _attended / _total, 2)
```

## Display report
```
METHOD StudentReport.generate(student)
    PRINT header and student.describe()
    FOR (i, subject, mark) IN enumerate(exam.marks) PRINT line
    PRINT average, grade, highest, lowest, attendance, PASS/FAIL (all marks ≥ pass_mark)
```

## Save / load
```
METHOD CSVStorage.save(students)
    OPEN students.csv, marks.csv, attendance.csv for writing; write headers
    FOR EACH student (sorted by roll)
        WRITE identity row, one row per subject mark, one attendance row
    ON OSError RAISE StorageError

METHOD CSVStorage.load()
    IF students.csv missing THEN RETURN empty system
    FOR EACH row in students.csv  create UG/PG object (bad rows → warning)
    FOR EACH row in marks.csv     enter_marks on the right student (bad rows → warning)
    FOR EACH row in attendance.csv set Attendance (bad rows → warning)
```
