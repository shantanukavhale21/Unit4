"""storage.py - CSV persistence: students.csv, marks.csv, attendance.csv."""
import csv
import os

from exceptions import StorageError
from models import STUDENT_TYPES, Student

FILES = {"students": ["roll_no", "name", "department", "level"],
         "marks": ["roll_no", "subject", "marks"],
         "attendance": ["roll_no", "attended", "total"]}


class CSVStorage:
    def __init__(self, folder):
        self.folder = folder

    def _path(self, kind):
        return os.path.join(self.folder, f"{kind}.csv")

    def save(self, students):
        """Write all three CSV files from a {roll: Student} mapping."""
        try:
            os.makedirs(self.folder, exist_ok=True)
            with open(self._path("students"), "w", newline="", encoding="utf-8") as fs, \
                 open(self._path("marks"), "w", newline="", encoding="utf-8") as fm, \
                 open(self._path("attendance"), "w", newline="", encoding="utf-8") as fa:
                ws = csv.writer(fs); wm = csv.writer(fm); wa = csv.writer(fa)
                ws.writerow(FILES["students"]); wm.writerow(FILES["marks"]); wa.writerow(FILES["attendance"])
                for roll in sorted(students):
                    s = students[roll]
                    ws.writerow([s.roll_no, s.name, s.department, s.level])
                    for subject, mark in s.examination.marks.items():
                        wm.writerow([s.roll_no, subject, mark])
                    wa.writerow([s.roll_no, s.attendance.attended, s.attendance.total])
        except OSError as err:
            raise StorageError(f"Could not save data: {err}") from err

    def load(self):
        """Return ({roll: Student}, [warnings]). Missing files give an empty system."""
        students, warnings = {}, []
        try:
            with open(self._path("students"), newline="", encoding="utf-8") as f:
                for n, row in enumerate(csv.DictReader(f), 2):
                    try:
                        cls = STUDENT_TYPES.get(row["level"], Student)
                        s = cls(row["roll_no"], row["name"], row["department"])
                        students[s.roll_no] = s
                    except (ValueError, KeyError, TypeError) as err:
                        warnings.append(f"students.csv line {n}: {err}")
        except FileNotFoundError:
            return {}, []
        except OSError as err:
            raise StorageError(f"Could not read students: {err}") from err
        self._load_child("marks", students, warnings,
                         lambda s, r: s.examination.enter_marks(r["subject"], r["marks"]))
        self._load_child("attendance", students, warnings, self._set_attendance)
        return students, warnings

    @staticmethod
    def _set_attendance(student, row):
        from models import Attendance
        student.attendance = Attendance(int(row["attended"]), int(row["total"]))

    def _load_child(self, kind, students, warnings, apply):
        try:
            with open(self._path(kind), newline="", encoding="utf-8") as f:
                for n, row in enumerate(csv.DictReader(f), 2):
                    try:
                        apply(students[int(row["roll_no"])], row)
                    except (ValueError, KeyError, TypeError) as err:
                        warnings.append(f"{kind}.csv line {n}: {err}")
        except FileNotFoundError:
            pass
        except OSError as err:
            raise StorageError(f"Could not read {kind}: {err}") from err

    def export_report(self, text, name):
        """Save a text report under <folder>/../reports/<name>.txt."""
        try:
            folder = os.path.join(os.path.dirname(self.folder.rstrip(os.sep)), "reports")
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, f"{name}.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            return path
        except OSError as err:
            raise StorageError(f"Could not write report: {err}") from err
