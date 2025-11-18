groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Мария",
        "surname": "Кузнецова",
        "exams": ["Математика", "Физика", "Химия"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Анна",
        "surname": "Сидорова",
        "exams": ["Биология", "География", "Литература"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Васильев",
        "exams": ["Информатика", "Web", "ИС"],
        "marks": [4, 5, 3]
    },
    {
        "name": "Елена",
        "surname": "Павлова",
        "exams": ["История", "Философия", "КТП"],
        "marks": [3, 3, 4]
    }
]

def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

def filter_students_by_average_mark(students):
    threshold = float(input("Введите минимальный средний балл для фильтрации: "))
    filtered_students = []
    for student in students:
        average_mark = sum(student["marks"]) / len(student["marks"])
        if average_mark > threshold:
            filtered_students.append(student)
    print_students(filtered_students)

filter_students_by_average_mark(groupmates)
