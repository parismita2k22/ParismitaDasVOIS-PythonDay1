# student_functions.py
class Student:
    def __init__(self, student_id, name, age, gender):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.gender = gender
        self.attendance = 0
        self.marks = []

    def add_marks(self, marks):
        self.marks.append(marks)

    def get_details(self):
        return f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}"

    def update_attendance(self, status):
        if status == "present":
            self.attendance += 1
        else:
            self.attendance -= 1

    def get_attendance(self):
        return self.attendance

