"""models.py - domain classes: Person, Student (+ subclasses), Subject,
Attendance, Examination and the abstract Report hierarchy.

OOP concepts demonstrated
  Encapsulation : private attributes (_marks, _attended) exposed via properties/methods
  Inheritance   : Student(Person); Undergraduate/PostgraduateStudent(Student)
  Polymorphism  : grade_scale / pass_mark overridden; Report.generate() per subclass
  Abstraction   : Person and Report are abstract base classes (abc.ABC)
"""
from abc import ABC, abstractmethod

from exceptions import InvalidAttendanceError, InvalidMarksError


class Subject:
    """A course subject with a maximum mark."""

    def __init__(self, code, name, max_marks=100):
        self.code, self.name, self.max_marks = code, name, max_marks

    def __repr__(self):
        return f"Subject({self.code!r}, {self.name!r})"


DEFAULT_SUBJECTS = [Subject("MA101", "Maths"), Subject("PH101", "Physics"),
                    Subject("CH101", "Chemistry"), Subject("EN101", "English"),
                    Subject("CS101", "Computer Science")]


class Attendance:
    """Tracks classes attended out of classes held (encapsulated counters)."""

    def __init__(self, attended=0, total=0):
        if total < 0 or attended < 0 or attended > total:
            raise InvalidAttendanceError(f"Invalid attendance {attended}/{total}")
        self._attended, self._total = int(attended), int(total)

    def record(self, present):
        """Record one class: True = present, False = absent."""
        self._total += 1
        self._attended += bool(present)

    @property
    def attended(self):
        return self._attended

    @property
    def total(self):
        return self._total

    @property
    def percentage(self):
        return round(100 * self._attended / self._total, 2) if self._total else 0.0


class Examination:
    """Holds one student's marks, validating every entry."""

    def __init__(self, subjects=None):
        self._subjects = {s.name: s for s in (subjects or DEFAULT_SUBJECTS)}
        self._marks = {}

    def enter_marks(self, subject_name, marks):
        if subject_name not in self._subjects:
            raise InvalidMarksError(f"Unknown subject {subject_name!r}")
        try:
            value = float(marks)
        except (TypeError, ValueError):
            raise InvalidMarksError(f"Marks must be numeric, got {marks!r}")
        limit = self._subjects[subject_name].max_marks
        if not 0 <= value <= limit:        # also rejects NaN
            raise InvalidMarksError(f"Marks for {subject_name} must be 0-{limit}, got {marks!r}")
        self._marks[subject_name] = value

    @property
    def marks(self):
        return dict(self._marks)           # copy: callers cannot mutate internal state

    def average(self):
        return sum(self._marks.values()) / len(self._marks) if self._marks else 0.0

    def highest(self):
        return max(self._marks.items(), key=lambda kv: kv[1]) if self._marks else None

    def lowest(self):
        return min(self._marks.items(), key=lambda kv: kv[1]) if self._marks else None


class Person(ABC):
    """Abstract base class for anyone in the system."""

    def __init__(self, name):
        name = str(name).strip()
        if not name:
            raise ValueError("Name cannot be empty")
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    @abstractmethod
    def describe(self):
        """One-line description (implemented by subclasses)."""


class Student(Person):
    """A student with marks and attendance."""

    level = "General"
    PASS_MARK = 40
    GRADE_SCALE = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")]

    def __init__(self, roll_no, name, department, subjects=None):
        super().__init__(name)
        self._roll_no = int(roll_no)
        if self._roll_no <= 0:
            raise ValueError("Roll number must be positive")
        self.department = str(department).strip()
        self.examination = Examination(subjects)
        self.attendance = Attendance()

    @property
    def roll_no(self):
        return self._roll_no

    # ---- behaviour that subclasses override (polymorphism) ----
    @property
    def grade_scale(self):
        return self.GRADE_SCALE

    @property
    def pass_mark(self):
        return self.PASS_MARK

    # ---- shared behaviour ----
    def average(self):
        return self.examination.average()

    def grade(self):
        avg = self.average()
        for cutoff, letter in self.grade_scale:
            if avg >= cutoff:
                return letter
        return "F"

    def has_passed(self):
        marks = self.examination.marks
        return bool(marks) and all(m >= self.pass_mark for m in marks.values())

    def describe(self):
        return f"[{self.level}] {self._roll_no} - {self.name} ({self.department})"

    def display_report(self):
        return StudentReport().generate(self)

    def __repr__(self):
        return f"{type(self).__name__}({self._roll_no}, {self.name!r})"


class UndergraduateStudent(Student):
    level = "UG"
    PASS_MARK = 40


class PostgraduateStudent(Student):
    """Stricter pass mark and grade boundaries."""
    level = "PG"
    PASS_MARK = 50
    GRADE_SCALE = [(95, "A+"), (85, "A"), (75, "B"), (65, "C"), (55, "D")]


STUDENT_TYPES = {"UG": UndergraduateStudent, "PG": PostgraduateStudent}


class Report(ABC):
    """Abstract report: each subclass decides how to render its data."""

    @abstractmethod
    def generate(self, source):
        """Return the report as text."""


class StudentReport(Report):
    def generate(self, student):
        exam, att = student.examination, student.attendance
        lines = ["=" * 46, f"REPORT CARD - {student.name}", student.describe(), "-" * 46]
        for i, (subject, mark) in enumerate(exam.marks.items(), 1):
            lines.append(f"{i}. {subject:<20}{mark:>8.1f}")
        hi, lo = exam.highest(), exam.lowest()
        lines += ["-" * 46,
                  f"Average    : {student.average():.2f}",
                  f"Grade      : {student.grade()}",
                  f"Highest    : {hi[0]} ({hi[1]:.1f})" if hi else "Highest    : n/a",
                  f"Lowest     : {lo[0]} ({lo[1]:.1f})" if lo else "Lowest     : n/a",
                  f"Attendance : {att.percentage:.2f}% ({att.attended}/{att.total})",
                  f"Result     : {'PASS' if student.has_passed() else 'FAIL'}"
                  f" (pass mark {student.pass_mark})", "=" * 46]
        return "\n".join(lines)


class ClassReport(Report):
    def generate(self, students):
        students = sorted(students, key=lambda s: s.average(), reverse=True)
        lines = ["=" * 58, "CLASS REPORT", "=" * 58,
                 f"{'Rank':<6}{'Roll':<8}{'Name':<20}{'Avg':>7}{'Grade':>7}{'Att%':>8}"]
        for rank, s in enumerate(students, 1):
            lines.append(f"{rank:<6}{s.roll_no:<8}{s.name:<20}{s.average():>7.2f}"
                         f"{s.grade():>7}{s.attendance.percentage:>8.2f}")
        if students:
            lines.append(f"Class average: {sum(s.average() for s in students) / len(students):.2f}")
        return "\n".join(lines)


class AttendanceReport(Report):
    def generate(self, students):
        lines = ["ATTENDANCE REPORT", "-" * 40]
        for s in sorted(students, key=lambda s: s.attendance.percentage):
            flag = "  << below 75%" if s.attendance.percentage < 75 else ""
            lines.append(f"{s.roll_no:<8}{s.name:<20}{s.attendance.percentage:>6.2f}%{flag}")
        return "\n".join(lines)
