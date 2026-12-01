"""Functional, exception, file and OOP-concept tests for Unit 4."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from exceptions import *            # noqa: F401,F403
from models import *                # noqa: F401,F403
from storage import CSVStorage
from system import AcademicSystem

SUBJ = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]


def loaded_system(tmp=None):
    s = AcademicSystem(CSVStorage(tmp) if tmp else None)
    s.add_student(1, "Asha Rao", "CSE", "UG")
    s.add_student(2, "Bo Lin", "ECE", "PG")
    for subj, m in zip(SUBJ, [90, 85, 78, 92, 88]):
        s.enter_marks(1, subj, m)
    for subj, m in zip(SUBJ, [52, 60, 48, 70, 66]):
        s.enter_marks(2, subj, m)
    for present in [True] * 9 + [False]:
        s.record_attendance(1, present)
    return s


class TestOOPConcepts(unittest.TestCase):
    def test_abstraction(self):
        with self.assertRaises(TypeError):
            Person("x")
        with self.assertRaises(TypeError):
            Report()

    def test_inheritance(self):
        ug = UndergraduateStudent(1, "A", "CSE")
        self.assertIsInstance(ug, Student)
        self.assertIsInstance(ug, Person)

    def test_polymorphic_grading_and_pass_mark(self):
        ug, pg = UndergraduateStudent(1, "A", "X"), PostgraduateStudent(2, "B", "X")
        for s in (ug, pg):
            for subj in SUBJ:
                s.examination.enter_marks(subj, 52)
        self.assertEqual((ug.grade(), ug.has_passed()), ("D", True))   # 52 >= 50 on UG scale
        self.assertEqual((pg.grade(), pg.has_passed()), ("F", True))   # PG: D starts at 55
        self.assertEqual({type(s).level for s in (ug, pg)}, {"UG", "PG"})

    def test_polymorphic_reports(self):
        s = loaded_system()
        for report in (StudentReport(), ClassReport(), AttendanceReport()):
            self.assertIsInstance(report, Report)
        self.assertIn("CLASS REPORT", s.class_report())
        self.assertIn("ATTENDANCE REPORT", s.attendance_report())

    def test_encapsulation(self):
        s = loaded_system().search_student(1)
        s.examination.marks["Maths"] = 0          # modifies a copy only
        self.assertEqual(s.examination.marks["Maths"], 90)
        with self.assertRaises(AttributeError):
            s.roll_no = 5                         # read-only property


class TestFunctional(unittest.TestCase):
    def test_average_grade_attendance(self):
        s = loaded_system()
        self.assertAlmostEqual(s.calculate_average(1), 86.6)
        self.assertEqual(s.search_student(1).grade(), "A")
        self.assertEqual(s.search_student(1).attendance.percentage, 90.0)

    def test_pg_stricter_scale(self):
        s = loaded_system()
        self.assertAlmostEqual(s.calculate_average(2), 59.2)
        self.assertEqual(s.search_student(2).grade(), "D")   # PG: 55 <= 59.2 < 65

    def test_topper_and_class_average(self):
        s = loaded_system()
        self.assertEqual(s.topper().name, "Asha Rao")
        self.assertAlmostEqual(s.class_average(), (86.6 + 59.2) / 2)
        self.assertIsNone(AcademicSystem().topper())
        self.assertEqual(AcademicSystem().class_average(), 0.0)

    def test_update_search_delete(self):
        s = loaded_system()
        s.update_student(1, name="Asha R.")
        self.assertEqual(s.search_by_name("asha r")[0].roll_no, 1)
        s.delete_student(1)
        with self.assertRaises(RecordNotFoundError):
            s.search_student(1)

    def test_report_card_text(self):
        text = loaded_system().display_report(1)
        for part in ("Asha Rao", "Average    : 86.60", "Grade      : A", "90.00%", "PASS"):
            self.assertIn(part, text)

    def test_attendance_tracking(self):
        a = Attendance()
        self.assertEqual(a.percentage, 0.0)
        a.record(True); a.record(False)
        self.assertEqual((a.attended, a.total, a.percentage), (1, 2, 50.0))


class TestExceptions(unittest.TestCase):
    def test_invalid_marks(self):
        s = loaded_system()
        for bad in (-1, 100.5, "abc", None, float("nan")):
            with self.assertRaises(InvalidMarksError):
                s.enter_marks(1, "Maths", bad)
        with self.assertRaises(InvalidMarksError):
            s.enter_marks(1, "Art", 50)
        self.assertEqual(s.search_student(1).examination.marks["Maths"], 90)  # unchanged

    def test_boundary_marks_accepted(self):
        s = loaded_system()
        s.enter_marks(1, "Maths", 0); s.enter_marks(1, "Maths", 100)

    def test_missing_and_duplicate(self):
        s = loaded_system()
        for bad in (99, "abc", None):
            with self.assertRaises(RecordNotFoundError):
                s.search_student(bad)
        with self.assertRaises(DuplicateRecordError):
            s.add_student(1, "Dup", "CSE")

    def test_invalid_attendance(self):
        with self.assertRaises(InvalidAttendanceError):
            Attendance(5, 3)

    def test_bad_person_data(self):
        with self.assertRaises(ValueError):
            Student(1, "   ", "CSE")
        with self.assertRaises(ValueError):
            Student(0, "A", "CSE")


class TestFiles(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "data")
            s = loaded_system(path)
            s.save()
            for name in ("students", "marks", "attendance"):
                self.assertTrue(os.path.exists(os.path.join(path, f"{name}.csv")))
            s2 = AcademicSystem(CSVStorage(path))
            self.assertEqual(s2.load(), [])
            self.assertEqual([x.roll_no for x in s2.students], [1, 2])
            self.assertIsInstance(s2.search_student(2), PostgraduateStudent)
            self.assertEqual(s2.search_student(1).examination.marks,
                             s.search_student(1).examination.marks)
            self.assertEqual(s2.search_student(1).attendance.percentage, 90.0)

    def test_missing_files_give_empty_system(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = AcademicSystem(CSVStorage(os.path.join(tmp, "nothing")))
            self.assertEqual(s.load(), [])
            self.assertEqual(s.students, [])

    def test_corrupt_rows_reported_not_fatal(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "data")
            loaded_system(path).save()
            with open(os.path.join(path, "marks.csv"), "a") as f:
                f.write("1,Maths,950\n9,Maths,50\n1,Maths,abc\n")
            s = AcademicSystem(CSVStorage(path))
            warnings = s.load()
            self.assertEqual(len(warnings), 3)
            self.assertEqual(s.search_student(1).examination.marks["Maths"], 90.0)

    def test_report_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            storage = CSVStorage(os.path.join(tmp, "data"))
            out = storage.export_report("hi", "r1")
            self.assertTrue(os.path.exists(out))


if __name__ == "__main__":
    unittest.main(verbosity=1)
