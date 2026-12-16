class StudentManager:
    ALLOWED_FIELDS = ["full_name", "date_of_birth", "gender",
                      "class_name", "phone", "email", "status"]

    def __init__(self, students=None):
        self._students = students if students is not None else []

    def get_all(self):
        return list(self._students)

    def find_by_id(self, student_id):
        for s in self._students:
            if s.student_id == student_id:
                return s
        return None

    def add_student(self, student):
        # ID đã có thì báo lỗi, không thêm
        if self.find_by_id(student.student_id) is not None:
            raise ValueError("Student ID already exists")
        self._students.append(student)

    def update_student(self, student_id, field, value):
        student = self.find_by_id(student_id)
        if student is None:
            raise ValueError("Student not found")
        if field not in self.ALLOWED_FIELDS:
            raise ValueError("Invalid field")
        setattr(student, field, value)

    def filter_by_class(self, class_name):
        return [s for s in self._students if s.class_name == class_name]

    def filter_by_status(self, status):
        return [s for s in self._students if s.status == status]

    def get_active_students(self):
        return self.filter_by_status("Active")