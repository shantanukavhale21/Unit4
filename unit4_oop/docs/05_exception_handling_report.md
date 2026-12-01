# Exception Handling Report – Unit 4

All custom errors derive from `AcademicError`, plus the matching built-in type so they can be caught either way.

| Situation | Exception | Raised by | Result |
|---|---|---|---|
| Marks non-numeric, NaN, < 0 or > 100; unknown subject | `InvalidMarksError` | `Examination.enter_marks` | Rejected; old mark kept |
| Attended > total or negative | `InvalidAttendanceError` | `Attendance.__init__` | Rejected |
| Roll number not found / not a number | `RecordNotFoundError` | `AcademicSystem.search_student` | "No student with roll number …" |
| Duplicate roll | `DuplicateRecordError` | `AcademicSystem.add_student` | Rejected |
| Empty name / roll ≤ 0 | `ValueError` | `Person`, `Student` | Message shown |
| Missing data files | `FileNotFoundError` | `CSVStorage.load` | Handled: empty system |
| Corrupt CSV row | ValueError / KeyError | `CSVStorage.load` | Row skipped, warning list returned |
| Disk/permission error | `StorageError` (OSError) | `CSVStorage.save/load/export_report` | "Error: Could not save data …" |
| Closed input / Ctrl-C | `EOFError`, `KeyboardInterrupt` | `input()` | Save and exit cleanly |

The menu loop in `main.py` catches `AcademicError` and `ValueError`, prints the message and returns to the menu, so no input can terminate the program. See `screenshots/sample_run.txt` (marks 150, unknown roll 77, duplicate roll 1, invalid menu `abc`).
