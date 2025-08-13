class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
    
    def __str__(self):
        avg_grade = self.formula()
        return f"Студент: {self.name} {self.surname}\nСредний балл: {avg_grade}"
    
    def formula(self):
        if not self.grades:
            return 0
        all_grades = [grade for course_grades in self.grades.values() for grade in course_grades]
        return round(sum(all_grades) / len(all_grades), 1)

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

class Lecturer(Mentor):
    def __str__(self):
        return f"Лектор: {self.name} {self.surname}"

class Reviewer(Mentor):
    def __str__(self):
        return f"Проверяющий: {self.name} {self.surname}"


student = Student('Ольга', 'Алёхина', 'Ж')
student.courses_in_progress = ['Python', 'Java']
student.grades = {'Python': [6, 9, 10], 'Java': [3, 3]}

print(student)
