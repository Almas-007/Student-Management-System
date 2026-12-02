from models.student import Student
from models.result import Result
from services.student_manager import StudentManager
from services.result_manager import ResultManager
from utils import validators as v
from utils.file_handler import (load_students, save_students,
                                load_results, save_results)

MENU = """
===== STUDENT MANAGEMENT SYSTEM =====
1. Add student
2. Update student
3. Filter students by class
4. Filter students by status
5. Display active students
6. Add result
7. Update grade
8. Update result status
9. Search results by student ID
10. Show results (sorted by status, desc)
11. Show Pass results
12. Save data
0. Exit
"""

# Moi truong sinh vien -> (ham kiem tra, thong bao loi)
STUDENT_CHECKS = {
    "full_name": (v.is_valid_name, "letters and spaces only"),
    "date_of_birth": (v.is_valid_date, "dd/mm/yyyy, real date"),
    "gender": (v.is_valid_gender, "Male or Female"),
    "class_name": (v.is_valid_class, "letters + digits, e.g. SE1901"),
    "phone": (v.is_valid_phone, "10 digits, starts with 0"),
    "email": (v.is_valid_email, "must end with fpt.edu.vn"),
    "status": (v.is_valid_student_status, "Active/Inactive/Graduated"),
}


def ask(prompt, check, error):
    """Hoi den khi nhap dung."""
    while True:
        value = input(prompt).strip()
        if check(value):
            return value
        print("Invalid:", error)


def show_list(items):
    if not items:
        print("(no records)")
    for item in items:
        print(item)


def add_student(sm):
    sid = ask("Student ID (SE00001): ", v.is_valid_student_id, "SE + 5 digits")
    name = ask("Full name: ", v.is_valid_name, "letters and spaces only")
    dob = ask("Date of birth (dd/mm/yyyy): ", v.is_valid_date, "bad date")
    gender = ask("Gender (Male/Female): ", v.is_valid_gender, "Male or Female")
    cls = ask("Class (e.g. SE1901): ", v.is_valid_class, "letters + digits")
    phone = ask("Phone (10 digits): ", v.is_valid_phone, "10 digits, starts with 0")
    email = ask("Email: ", v.is_valid_email, "must end with fpt.edu.vn")
    status = ask("Status (Active/Inactive/Graduated): ",
                 v.is_valid_student_status, "bad status")
    sm.add_student(Student(sid, name, dob, gender, cls, phone, email, status))
    print("Student added.")


def update_student(sm):
    sid = input("Student ID: ").strip()
    print("Fields:", ", ".join(STUDENT_CHECKS))
    field = input("Field to update: ").strip()
    if field not in STUDENT_CHECKS:
        raise ValueError("Invalid field")
    check, error = STUDENT_CHECKS[field]
    value = ask("New value: ", check, error)
    sm.update_student(sid, field, value)
    print("Student updated.")


def filter_by_class(sm):
    class_name = input("Class name: ").strip()
    show_list(sm.filter_by_class(class_name))


def filter_by_status(sm):
    status = ask("Status (Active/Inactive/Graduated): ",
                 v.is_valid_student_status, "bad status")
    show_list(sm.filter_by_status(status))


def add_result(sm, rm):
    sid = ask("Student ID: ", v.is_valid_student_id, "SE + 5 digits")
    if sm.find_by_id(sid) is None:
        raise ValueError("Student not found")
    cid = ask("Course ID (e.g. PFP191): ", v.is_valid_course_id, "letters + digits")
    cname = ask("Course name: ", lambda s: s != "", "cannot be empty")
    sem = ask("Semester (e.g. Fall2026): ", v.is_valid_semester, "letters + digits")
    credits = int(ask("Credits: ", v.is_valid_credits, "integer > 0"))
    fe = v.parse_grade(ask("Grade FE (0-10, blank if none): ", v.is_valid_grade, "0-10 or blank"))
    re_ = v.parse_grade(ask("Grade RE (0-10, blank if none): ", v.is_valid_grade, "0-10 or blank"))
    result = Result(sid, cid, cname, sem, credits, fe, re_, "")
    rm.add_result(result)
    print("Result added. Status:", result.status or "Not graded")


def update_grade(rm):
    sid = ask("Student ID: ", v.is_valid_student_id, "SE + 5 digits")
    cid = ask("Course ID: ", v.is_valid_course_id, "letters + digits")
    fe = v.parse_grade(ask("New grade FE (blank if none): ", v.is_valid_grade, "0-10 or blank"))
    re_ = v.parse_grade(ask("New grade RE (blank if none): ", v.is_valid_grade, "0-10 or blank"))
    rm.update_grade(sid, cid, fe, re_)
    print("Grade updated.")


def update_status(rm):
    sid = ask("Student ID: ", v.is_valid_student_id, "SE + 5 digits")
    cid = ask("Course ID: ", v.is_valid_course_id, "letters + digits")
    status = ask("New status (Pass/Fail): ", lambda s: s in ("Pass", "Fail"), "Pass or Fail")
    rm.update_status(sid, cid, status)
    print("Status updated.")


def search_results(rm):
    sid = ask("Student ID: ", v.is_valid_student_id, "SE + 5 digits")
    show_list(rm.search_by_student_id(sid))


def save_all(sm, rm):
    save_students(sm.get_all())
    save_results(rm.get_all())


def main():
    sm = StudentManager(load_students())
    rm = ResultManager(load_results())
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                add_student(sm)
            elif choice == "2":
                update_student(sm)
            elif choice == "3":
                filter_by_class(sm)
            elif choice == "4":
                filter_by_status(sm)
            elif choice == "5":
                show_list(sm.get_active_students())
            elif choice == "6":
                add_result(sm, rm)
            elif choice == "7":
                update_grade(rm)
            elif choice == "8":
                update_status(rm)
            elif choice == "9":
                search_results(rm)
            elif choice == "10":
                show_list(rm.get_sorted_by_status())
            elif choice == "11":
                show_list(rm.get_pass_results())
            elif choice == "12":
                save_all(sm, rm)
                print("Saved.")
            elif choice == "0":
                save_all(sm, rm)
                print("Saved. Bye!")
                break
            else:
                print("Invalid choice. Please choose 0-12.")
        except ValueError as e:
            print("Error:", e)
        except Exception as e:
            print("Unexpected error:", e)


if __name__ == "__main__":
    main()
