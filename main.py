import json
import os
from utils import calculate_bonus, translate

FILENAME = "MyData.json"


def is_valid(data):
    try:
        exp = data["experience"]
        salary = data["salary"]
        return 0 <= exp <= 70 and salary > 0
    except:
        return False


# 1. Читання файлу
if not os.path.exists(FILENAME):
    data = None
else:
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not is_valid(data):
            data = None
    except:
        data = None


# 2. Якщо файл відсутній або некоректний
if data is None:
    experience = int(input("Введіть стаж (кількість років): "))
    salary = float(input("Введіть розмір зарплати (грн): "))
    lang = input("Введіть мову інтерфейсу: ")

    data = {
        "experience": experience,
        "salary": salary,
        "lang": lang
    }

    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print("Дані збережено в файл MyData.json")
    exit()


# 3. Якщо дані коректні
lang = data.get("lang", "uk")
if lang not in ["uk", "en"]:
    lang = "uk"

salary = data["salary"]
experience = data["experience"]

percent, bonus, total = calculate_bonus(salary, experience)

print(translate(lang, "language"))
print(f"{translate(lang, 'salary')}: {salary:.0f} грн. {translate(lang, 'experience')}: {experience} {translate(lang, 'years')}.")

print()
print(f"{translate(lang, 'bonus_percent')}: {percent}%")
print(f"{translate(lang, 'bonus_money')}: {bonus:.0f} грн")
print(f"{translate(lang, 'total')}: {total:.0f} грн")