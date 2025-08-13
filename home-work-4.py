class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.grades = {}
    
    def rate_lecture(self, lecturer, course, grade):
        if course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"
    
    def __str__(self):
        avg = sum(sum(grades) for grades in self.grades.values()) / sum(len(grades) for grades in self.grades.values()) if self.grades else 0
        return f"Студент: {self.name} {self.surname}, Средний балл: {round(avg, 1)}"

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def __str__(self):
        avg = sum(sum(grades) for grades in self.grades.values()) / sum(len(grades) for grades in self.grades.values()) if self.grades else 0
        return f"Лектор: {self.name} {self.surname}, Средняя оценка: {round(avg, 1)}"

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if course in self.courses_attached:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"
    
    def __str__(self):
        return f"Проверяющий: {self.name} {self.surname}"


def avg_student_grade(students, course):
    grades = [grade for s in students for grade in s.grades.get(course, [])]
    return round(sum(grades)/len(grades), 1) if grades else 0

def avg_lecturer_grade(lecturers, course):
    grades = [grade for l in lecturers for grade in l.grades.get(course, [])]
    return round(sum(grades)/len(grades), 1) if grades else 0


student1 = Student("Иван", "Иванов")
student2 = Student("Петр", "Петров")

lecturer1 = Lecturer("Анна", "Андреева")
lecturer2 = Lecturer("Сергей", "Сергеев")

reviewer1 = Reviewer("Ольга", "Олегина")
reviewer2 = Reviewer("Дмитрий", "Дмитриев")


lecturer1.courses_attached = ["Python"]
lecturer2.courses_attached = ["Java"]
reviewer1.courses_attached = ["Python"]
reviewer2.courses_attached = ["Java"]


student1.rate_lecture(lecturer1, "Python", 8)
student1.rate_lecture(lecturer1, "Python", 9)
student2.rate_lecture(lecturer2, "Java", 7)

reviewer1.rate_hw(student1, "Python", 9)
reviewer2.rate_hw(student2, "Java", 8)


print(student1)
print(student2)
print(lecturer1)
print(lecturer2)
print(reviewer1)
print(reviewer2)


print(f"\nСредний балл студентов по Python: {avg_student_grade([student1, student2], 'Python')}")
print(f"Средний балл лекторов по Java: {avg_lecturer_grade([lecturer1, lecturer2], 'Java')}")
