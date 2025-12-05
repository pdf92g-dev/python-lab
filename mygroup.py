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
        "surname": "Сидорова",
        "exams": ["Математика", "Физика", "Химия"],
        "marks": [3, 4, 5]
    },
    {
        "name": "Анна",
        "surname": "Кузнецова",
        "exams": ["Литература", "Русский", "История"],
        "marks": [5, 5, 4]
    }
]

# Функция вывода всех студентов
def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), 
              str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))

# Функция фильтрации по среднему баллу
def filter_by_average(students, threshold):
    filtered = []
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg >= threshold:
            filtered.append(student)
    return filtered

# Проверка работы
print("Все студенты:")
print_students(groupmates)

# Ввод от пользователя
threshold = float(input("\nВведите минимальный средний балл для фильтрации: "))
filtered_students = filter_by_average(groupmates, threshold)

print(f"\nСтуденты со средним баллом выше {threshold}:")
if filtered_students:
    print_students(filtered_students)
else:
    print("Нет студентов с таким средним баллом")