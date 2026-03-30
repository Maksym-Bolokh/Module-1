def calculate_bonus(salary, experience):
    if 2 <= experience < 5:
        percent = 2
    elif 5 <= experience < 10:
        percent = 5
    elif experience >= 10:
        percent = 10
    else:
        percent = 0

    bonus = salary * percent / 100
    total = salary + bonus

    return percent, bonus, total


def translate(lang, key):
    texts = {
        "uk": {
            "language": "Мова: Українська",
            "salary": "Зарплата",
            "experience": "Стаж",
            "bonus_percent": "Надбавка (%)",
            "bonus_money": "Надбавка (грн)",
            "total": "Всього",
            "years": "роки",
        },
        "en": {
            "language": "Language: English",
            "salary": "Salary",
            "experience": "Experience",
            "bonus_percent": "Bonus (%)",
            "bonus_money": "Bonus (UAH)",
            "total": "Total",
            "years": "years",
        }
    }

    return texts.get(lang, texts["uk"]).get(key, "")