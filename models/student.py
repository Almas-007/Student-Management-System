class Student:
    def __init__(self, student_id, full_name, date_of_birth, gender,
                 class_name, phone, email, status):
        self._student_id = student_id
        self._full_name = full_name
        self._date_of_birth = date_of_birth
        self._gender = gender
        self._class_name = class_name
        self._phone = phone
        self._email = email
        self._status = status

    @property
    def student_id(self):
        return self._student_id

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        self._full_name = value

    @property
    def date_of_birth(self):
        return self._date_of_birth

    @date_of_birth.setter
    def date_of_birth(self, value):
        self._date_of_birth = value

    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        self._gender = value

    @property
    def class_name(self):
        return self._class_name

    @class_name.setter
    def class_name(self, value):
        self._class_name = value

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    def __str__(self):
        return " | ".join([
            self._student_id,
            self._full_name,
            self._date_of_birth,
            self._gender,
            self._class_name,
            self._phone,
            self._email,
            self._status
        ])

    def to_line(self):
        return "|".join([
            self._student_id,
            self._full_name,
            self._date_of_birth,
            self._gender,
            self._class_name,
            self._phone,
            self._email,
            self._status
        ])

    @staticmethod
    def from_line(line):
        parts = line.strip().split("|")

        if len(parts) != 8:
            raise ValueError("Invalid student line")

        return Student(*parts)