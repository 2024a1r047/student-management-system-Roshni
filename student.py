class Student:
    total_students = 0

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def display(self):
        print("-" * 30)
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {self.get_grade()}")
        print("-" * 30)
        

    def get_grade(self):
        return Student.calculate_grade(self.marks)

    @staticmethod
    def calculate_grade(marks):
        if 90 <= marks <= 100:
            return "A+"
        elif 80 <= marks <= 89:
            return "A"
        elif 70 <= marks <= 79:
            return "B"
        elif 60 <= marks <= 69:
            return "C"
        elif 40 <= marks <= 59:
            return "D"
        else:
            return "Fail"

    @classmethod
    def get_total_students(cls):
        return cls.total_students