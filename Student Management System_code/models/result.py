class Result:
    def __init__(self, student_id, course_id, course_name, semester,
                 credits, grade_fe, grade_re, status):
        self._student_id = student_id
        self._course_id = course_id
        self._course_name = course_name
        self._semester = semester
        self._credits = credits
        self._grade_fe = grade_fe
        self._grade_re = grade_re
        self._status = status

    @property
    def student_id(self):
        return self._student_id

    @property
    def course_id(self):
        return self._course_id

    @property
    def course_name(self):
        return self._course_name

    @property
    def semester(self):
        return self._semester

    @property
    def credits(self):
        return self._credits

    @property
    def grade_fe(self):
        return self._grade_fe

    @grade_fe.setter
    def grade_fe(self, value):
        self._grade_fe = value

    @property
    def grade_re(self):
        return self._grade_re

    @grade_re.setter
    def grade_re(self, value):
        self._grade_re = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def calc_status(self):
        if self._grade_fe is None:
            return ""

        if self._grade_fe >= 5:
            return "Pass"

        if self._grade_re is not None and self._grade_re >= 5:
            return "Pass"

        return "Fail"

    def is_pass(self):
        return self.calc_status() == "Pass"

    def __str__(self):
        fe = "" if self._grade_fe is None else str(self._grade_fe)
        re_ = "" if self._grade_re is None else str(self._grade_re)

        return " | ".join([
            self._student_id,
            self._course_id,
            self._course_name,
            self._semester,
            str(self._credits),
            fe,
            re_,
            self._status
        ])

    def to_line(self):
        fe = "" if self._grade_fe is None else str(self._grade_fe)
        re_ = "" if self._grade_re is None else str(self._grade_re)

        return "|".join([
            self._student_id,
            self._course_id,
            self._course_name,
            self._semester,
            str(self._credits),
            fe,
            re_,
            self._status
        ])

    @staticmethod
    def from_line(line):
        parts = line.rstrip("\r\n").split("|")

        if len(parts) != 8:
            raise ValueError("Invalid result line")

        sid, cid, cname, sem, cred, fe, re_, status = parts

        fe = float(fe) if fe != "" else None
        re_ = float(re_) if re_ != "" else None

        return Result(
            sid, cid, cname, sem, int(cred), fe, re_, status
        )