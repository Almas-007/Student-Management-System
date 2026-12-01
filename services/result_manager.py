class ResultManager:
    def __init__(self, results=None):
        self._results = results if results is not None else []

    def get_all(self):
        return list(self._results)

    def find(self, student_id, course_id):
        for r in self._results:
            if r.student_id == student_id and r.course_id == course_id:
                return r
        return None

    @staticmethod
    def _check_re_without_fe(grade_fe, grade_re):
        if grade_re is not None and grade_fe is None:
            raise ValueError("Cannot have RE grade without FE grade")

    def add_result(self, result):
        # 1) trùng (student_id, course_id) -> báo lỗi
        if self.find(result.student_id, result.course_id) is not None:
            raise ValueError("Result already exists for this student and course")

        # 2) có RE mà chưa có FE -> báo lỗi
        self._check_re_without_fe(result.grade_fe, result.grade_re)

        # 3) tự tính status rồi thêm vào danh sách
        result.status = result.calc_status()
        self._results.append(result)

    def update_grade(self, student_id, course_id, grade_fe, grade_re):
        r = self.find(student_id, course_id)
        if r is None:
            raise ValueError("Result not found")
        self._check_re_without_fe(grade_fe, grade_re)
        r.grade_fe = grade_fe
        r.grade_re = grade_re
        r.status = r.calc_status()

    def update_status(self, student_id, course_id, status):
        r = self.find(student_id, course_id)
        if r is None:
            raise ValueError("Result not found")
        r.status = status

    def search_by_student_id(self, student_id):
        return [r for r in self._results if r.student_id == student_id]

    def get_sorted_by_status(self):
        # status GIẢM DẦN: Pass, rồi Fail, rồi rỗng
        return sorted(self._results, key=lambda r: r.status, reverse=True)

    def get_pass_results(self):
        return [r for r in self._results if r.is_pass()]
