"""system.py - AcademicSystem: the facade that coordinates everything."""
from exceptions import DuplicateRecordError, RecordNotFoundError
from models import (STUDENT_TYPES, AttendanceReport, ClassReport, Student,
                    StudentReport)
from storage import CSVStorage


class AcademicSystem:
    def __init__(self, storage=None):
        self._students = {}
        self.storage = storage

    # ---- student management ----
    def add_student(self, roll_no, name, department, level="UG"):
        roll = int(roll_no)
        if roll in self._students:
            raise DuplicateRecordError(f"Roll number {roll} already exists")
        student = STUDENT_TYPES.get(level.upper(), Student)(roll, name, department)
        self._students[roll] = student
        return student

    def search_student(self, roll_no):
        try:
            return self._students[int(roll_no)]
        except (KeyError, ValueError, TypeError):
            raise RecordNotFoundError(f"No student with roll number {roll_no!r}") from None

    def search_by_name(self, text):
        return [s for s in self._students.values() if text.strip().lower() in s.name.lower()]

    def update_student(self, roll_no, name=None, department=None):
        s = self.search_student(roll_no)
        if name is not None:
            s.name = name
        if department is not None:
            s.department = department.strip()
        return s

    def delete_student(self, roll_no):
        s = self.search_student(roll_no)
        del self._students[s.roll_no]
        return s

    @property
    def students(self):
        return sorted(self._students.values(), key=lambda s: s.roll_no)

    # ---- marks / attendance ----
    def enter_marks(self, roll_no, subject, marks):
        self.search_student(roll_no).examination.enter_marks(subject, marks)

    def record_attendance(self, roll_no, present):
        self.search_student(roll_no).attendance.record(present)

    def calculate_average(self, roll_no):
        return self.search_student(roll_no).average()

    def class_average(self):
        return sum(s.average() for s in self._students.values()) / len(self._students) if self._students else 0.0

    def topper(self):
        return max(self._students.values(), key=lambda s: s.average(), default=None)

    # ---- reports ----
    def display_report(self, roll_no):
        return StudentReport().generate(self.search_student(roll_no))

    def class_report(self):
        return ClassReport().generate(self.students)

    def attendance_report(self):
        return AttendanceReport().generate(self.students)

    # ---- persistence ----
    def save(self):
        self.storage.save(self._students)

    def load(self):
        self._students, warnings = self.storage.load()
        return warnings
