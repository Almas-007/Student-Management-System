import os

from models.student import Student
from models.result import Result

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STUDENTS_FILE = os.path.join(BASE_DIR, "data", "students.txt")
RESULTS_FILE = os.path.join(BASE_DIR, "data", "results.txt")


def _load(path, parser):
    items = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            for number, line in enumerate(f, start=1):
                if line.strip() == "":
                    continue

                try:
                    items.append(parser(line))
                except ValueError:
                    print(f"Warning: skipped bad line {number} in {path}")

    except FileNotFoundError:
        print(f"Warning: file not found: {path}")

    except PermissionError:
        print(f"Error: no permission to read {path}")

    return items


def _save(path, items):
    try:
        with open(path, "w", encoding="utf-8") as f:
            for item in items:
                f.write(item.to_line() + "\n")

        return True

    except PermissionError:
        print(f"Error: no permission to write {path}")
        return False


def load_students():
    return _load(STUDENTS_FILE, Student.from_line)


def save_students(students):
    return _save(STUDENTS_FILE, students)


def load_results():
    return _load(RESULTS_FILE, Result.from_line)


def save_results(results):
    return _save(RESULTS_FILE, results)