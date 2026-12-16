import re
from datetime import datetime


def is_valid_student_id(s):
    # "SE" + đúng 5 chữ số
    return re.fullmatch(r"SE\d{5}", s) is not None


def is_valid_name(s):
    # Không rỗng, chỉ chữ cái và khoảng trắng
    return s.strip() != "" and all(c.isalpha() or c == " " for c in s)


def is_valid_date(s):
    # dd/mm/yyyy, là ngày thật, không ở tương lai
    try:
        d = datetime.strptime(s, "%d/%m/%Y")
    except ValueError:
        return False
    return d <= datetime.now()


def is_valid_gender(s):
    return s in ("Male", "Female")


def is_valid_class(s):
    # Chữ + số, vd SE1901
    return re.fullmatch(r"[A-Za-z]+\d+", s) is not None


def is_valid_phone(s):
    # 10 chữ số, bắt đầu bằng 0
    return re.fullmatch(r"0\d{9}", s) is not None


def is_valid_email(s):
    # Đúng 1 "@" và kết thúc bằng "fpt.edu.vn"
    return s.count("@") == 1 and s.endswith("fpt.edu.vn")


def is_valid_student_status(s):
    return s in ("Active", "Inactive", "Graduated")


def is_valid_course_id(s):
    # Chữ + số, vd PFP191
    return re.fullmatch(r"[A-Za-z]+\d+", s) is not None


def is_valid_semester(s):
    # Chữ + số, vd Fall2026
    return re.fullmatch(r"[A-Za-z]+\d+", s) is not None


def is_valid_credits(s):
    # Số nguyên > 0
    return re.fullmatch(r"\d+", s) is not None and int(s) > 0


def is_valid_grade(s):
    # Để trống là hợp lệ (chưa chấm). Có gõ thì phải là số từ 0 đến 10.
    if s == "":
        return True
    try:
        g = float(s)
    except ValueError:
        return False
    return 0 <= g <= 10


def parse_grade(s):
    # "" -> None ; "4.9" -> 4.9
    return None if s == "" else float(s)
