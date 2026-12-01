"""main.py - console interface for the OOP Student Academic Management System."""
import os

from exceptions import AcademicError
from models import DEFAULT_SUBJECTS
from storage import CSVStorage
from system import AcademicSystem

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MENU = """
===== Student Academic Management System (OOP) =====
 1 Add student          6 Record attendance
 2 Search student       7 Student report card
 3 Update student       8 Class report
 4 Delete student       9 Attendance report
 5 Enter marks          10 Save    0 Save & exit
"""


def run(system):
    while True:
        print(MENU)
        try:
            c = input("Choice: ").strip()
            if c == "1":
                s = system.add_student(input("Roll: "), input("Name: "), input("Department: "),
                                       input("Level (UG/PG): ") or "UG")
                print("Added", s.describe())
            elif c == "2":
                key = input("Roll number or name: ")
                found = system.search_by_name(key) if not key.strip().isdigit() \
                    else [system.search_student(key)]
                print("\n".join(s.describe() for s in found) or "No matches.")
            elif c == "3":
                s = system.update_student(input("Roll: "), input("New name (blank=keep): ") or None,
                                          input("New department (blank=keep): ") or None)
                print("Updated", s.describe())
            elif c == "4":
                print("Deleted", system.delete_student(input("Roll: ")).describe())
            elif c == "5":
                roll = input("Roll: ")
                for subj in DEFAULT_SUBJECTS:
                    v = input(f"  {subj.name} (blank=skip): ")
                    if v.strip():
                        system.enter_marks(roll, subj.name, v)
                print("Marks saved in memory. Average:", round(system.calculate_average(roll), 2))
            elif c == "6":
                system.record_attendance(input("Roll: "), input("Present? (y/n): ").lower().startswith("y"))
                print("Attendance recorded.")
            elif c == "7":
                text = system.display_report(input("Roll: "))
                print(text)
            elif c == "8":
                print(system.class_report())
            elif c == "9":
                print(system.attendance_report())
            elif c == "10":
                system.save(); print("Saved.")
            elif c == "0":
                system.save(); print("Saved. Goodbye!"); return
            else:
                print("Invalid choice, enter a number from the menu.")
        except AcademicError as err:
            print("Error:", err.args[0] if err.args else err)
        except ValueError as err:
            print("Error:", err)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting."); system.save(); return


def main():
    system = AcademicSystem(CSVStorage(os.path.join(BASE, "data")))
    for w in system.load():
        print("Warning:", w)
    print(f"Loaded {len(system.students)} student(s).")
    run(system)


if __name__ == "__main__":
    main()
