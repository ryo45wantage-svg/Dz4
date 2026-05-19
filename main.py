class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        avg = self.average_grade()
        courses_progress = ", ".join(self.courses_in_progress)
        courses_finished = ", ".join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {courses_progress}\n"
                f"Завершенные курсы: {courses_finished}")

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average_grade() == other.average_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        avg = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg}")

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() < other.average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() > other.average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average_grade() == other.average_grade()
        return NotImplemented


reviewer1 = Reviewer("Иван", "Иванов")
reviewer2 = Reviewer("Мария", "Петрова")

lecturer1 = Lecturer("Алексей", "Смирнов")
lecturer2 = Lecturer("Елена", "Козлова")

student1 = Student("Дмитрий", "Волков", "м")
student2 = Student("Анна", "Морозова", "ж")

reviewer1.courses_attached = ["Python", "Git", "Java"]
reviewer2.courses_attached = ["Python", "JavaScript", "C++"]

lecturer1.courses_attached = ["Python", "Git", "Java"]
lecturer2.courses_attached = ["Python", "JavaScript", "C++"]

student1.courses_in_progress = ["Python", "Git", "Java"]
student1.finished_courses = ["Введение в программирование"]
student2.courses_in_progress = ["Python", "JavaScript", "C++"]
student2.finished_courses = ["Основы алгоритмов"]

reviewer1.rate_hw(student1, "Python", 9)
reviewer1.rate_hw(student1, "Python", 10)
reviewer1.rate_hw(student1, "Git", 8)
reviewer1.rate_hw(student1, "Java", 9)

reviewer2.rate_hw(student2, "Python", 8)
reviewer2.rate_hw(student2, "Python", 9)
reviewer2.rate_hw(student2, "JavaScript", 10)
reviewer2.rate_hw(student2, "C++", 7)

student1.rate_lecturer(lecturer1, "Python", 10)
student1.rate_lecturer(lecturer1, "Python", 9)
student1.rate_lecturer(lecturer1, "Git", 8)
student1.rate_lecturer(lecturer1, "Java", 9)

student2.rate_lecturer(lecturer2, "Python", 9)
student2.rate_lecturer(lecturer2, "Python", 8)
student2.rate_lecturer(lecturer2, "JavaScript", 10)
student2.rate_lecturer(lecturer2, "C++", 8)

def average_student_grade(students, course_name):
    all_grades = []
    for student in students:
        if course_name in student.grades:
            for grade in student.grades[course_name]:
                all_grades.append(grade)
    if len(all_grades) == 0:
        return 0
    return round(sum(all_grades) / len(all_grades), 1)

def average_lecturer_grade(lecturers, course_name):
    all_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            for grade in lecturer.grades[course_name]:
                all_grades.append(grade)
    if len(all_grades) == 0:
        return 0
    return round(sum(all_grades) / len(all_grades), 1)

print("\n" + "="*50)
print("ЗАДАНИЕ №4. ПОЛЕВЫЕ ИСПЫТАНИЯ")
print("="*50)

print("\n--- ПРОВЕРЯЮЩИЕ ---")
print(reviewer1)
print()
print(reviewer2)

print("\n--- ЛЕКТОРЫ ---")
print(lecturer1)
print()
print(lecturer2)

print("\n--- СТУДЕНТЫ ---")
print(student1)
print()
print(student2)

print("\n--- СРАВНЕНИЕ СТУДЕНТОВ ---")
print(f"{student1.name} {student1.surname}: {student1.average_grade()}")
print(f"{student2.name} {student2.surname}: {student2.average_grade()}")
if student1 > student2:
    print(f"{student1.name} {student1.surname} учится лучше")
elif student1 < student2:
    print(f"{student2.name} {student2.surname} учится лучше")
else:
    print("Студенты учатся одинаково")

print("\n--- СРАВНЕНИЕ ЛЕКТОРОВ ---")
print(f"{lecturer1.name} {lecturer1.surname}: {lecturer1.average_grade()}")
print(f"{lecturer2.name} {lecturer2.surname}: {lecturer2.average_grade()}")
if lecturer1 > lecturer2:
    print(f"{lecturer1.name} {lecturer1.surname} ведет лекции лучше")
elif lecturer1 < lecturer2:
    print(f"{lecturer2.name} {lecturer2.surname} ведет лекции лучше")
else:
    print("Лекторы ведут одинаково")

print("\n--- СРЕДНИЕ ОЦЕНКИ СТУДЕНТОВ ПО КУРСАМ ---")
courses = ["Python", "Git", "Java", "JavaScript", "C++"]
for course in courses:
    result = average_student_grade([student1, student2], course)
    if result > 0:
        print(f"{course}: {result}")

print("\n--- СРЕДНИЕ ОЦЕНКИ ЛЕКТОРОВ ПО КУРСАМ ---")
for course in courses:
    result = average_lecturer_grade([lecturer1, lecturer2], course)
    if result > 0:
        print(f"{course}: {result}")

print("\n--- РЕЗУЛЬТАТ ПО КУРСУ PYTHON ---")
print(f"Средняя оценка студентов за ДЗ: {average_student_grade([student1, student2], 'Python')}")
print(f"Средняя оценка лекторов за лекции: {average_lecturer_grade([lecturer1, lecturer2], 'Python')}")

print("\n" + "="*50)
print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ")
print("="*50)