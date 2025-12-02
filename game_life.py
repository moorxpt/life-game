import random

def get_age_group(age):
    if 1 <= age <= 18:
        return "child"
    elif 18 < age <= 30:
        return "young"
    elif 30 < age <= 50:
        return "adult"
    elif 50 < age <= 100:
        return "old"
    else:
        return "invalid"

def generate_life_story(name, age_group, education, habits, gender):

    # Привязка пола к тексту
    if gender.lower() in ["м", "муж", "мужчина"]:
        g_subj = "он"
        g_obj = "его"
    else:
        g_subj = "она"
        g_obj = "её"

    # Базовые элементы истории
    love_events = [
        f"{g_subj.capitalize()} встретил(а) любовь всей жизни, но она оказалась фанатом криптовалют — пережили вместе много странных времен.",
        f"{g_subj.capitalize()} влюбился(ась) в человека, который умел готовить лапшу — и это навсегда изменило судьбу.",
        f"Однажды {g_subj} нашёл(ла) своё счастье в человеке, который просто вовремя написал «привет»."
    ]

    success_events = [
        f"{g_subj.capitalize()} открыл(а) маленький бизнес — продавал(а) советы, которые никто не просил.",
        f"{g_subj.capitalize()} неожиданно стал(а) местной легендой благодаря своему таланту спать дольше всех.",
        f"{g_subj.capitalize()} добился(ась) успеха, хотя сам(а) не понял(а), как именно."
    ]

    drama_events = [
        f"{g_subj.capitalize()} чуть не потерял(а) себя, но спас(ла) ситуацию с помощью крепкого чая.",
        f"Судьба крутила {g_obj} как шаверму на гриле, но {g_subj} держал(а) удар.",
        f"{g_subj.capitalize()} однажды остался(ась) без планов и просто пошёл(шла) куда глаза глядят — и это было лучшее решение."
    ]

    # Образование влияет на путь
    edu_paths = {
        "9": f"{g_subj.capitalize()} рано понял(а), что жизнь — это приключение, и пошёл(шла) искать его без лишних дипломов.",
        "11": f"{g_subj.capitalize()} окончил(а) школу, взял(а) перевес знаний над скукой и отправился(ась) во взрослую жизнь.",
        "колледж": f"{g_subj.capitalize()} получил(а) среднее специальное образование и стал(а) мастером того, что действительно интересно.",
        "высшее": f"{g_subj.capitalize()} выжил(а) в университете, сдав то, что казалось невозможным."
    }

    # Вредные привычки влияют на смерть и vibe
    habit_outcomes = {
        "ничего": ("дожил(а) до глубокой старости", "естественным путём, мирно и красиво"),
        "курение": ("жил(а) насыщенно", "из-за проблем с лёгкими"),
        "алкоголь": ("прошёл(шла) много испытаний", "из-за последствий бурной молодости"),
        "энергетики": ("жил(а) на скорости света", "когда сердце сказало «давай без меня»"),
        "всё сразу": ("успел(а) многое", "потому что организм сказал «я пас» раньше времени"),
    }

    # Смерть зависит от возраста + привычек
    if age_group == "child":
        lived_years = random.randint(18, 30)
    elif age_group == "young":
        lived_years = random.randint(50, 70)
    elif age_group == "adult":
        lived_years = random.randint(65, 90)
    elif age_group == "old":
        lived_years = random.randint(75, 102)
    else:
        lived_years = 60

    phrase_life, phrase_death = habit_outcomes.get(habits, habit_outcomes["ничего"])

    # Финальная оценка счастья
    happiness = random.choice([
        "и ушёл(ла) с улыбкой.",
        "и чувствовал(а), что всё было не зря.",
        "и понял(а), что счастье было рядом всё это время.",
        "и сожалел(а) только о том, что слишком мало отдыхал(а)."
    ])

    story = f"""
История жизни {name}:

{edu_paths.get(education, "")}

{random.choice(love_events)}
{random.choice(success_events)}
{random.choice(drama_events)} В итоге {g_subj} {phrase_life}, прожив примерно {lived_years} лет,
и ушёл(ла) из жизни {phrase_death}… {happiness}
"""

    return story


def main():
    print("Добро пожаловать в симулятор жизни.\n")

    name = input("Введите имя: ").strip()
    age = int(input("Введите ваш возраст (1–100): "))
    gender = input("Ваш пол (м/ж): ").strip()

    print("\nВыберите образование:\n1 — 9 классов\n2 — 11 классов\n3 — Среднее специальное (колледж)\n4 — Высшее")
    edu_choice = input("Введите цифру: ").strip()

    education_map = {
        "1": "9",
        "2": "11",
        "3": "колледж",
        "4": "высшее"
    }
    education = education_map.get(edu_choice, "11")

    print("\nВыберите вредную привычку:\n1 — ничего\n2 — курение\n3 — алкоголь\n4 — энергетики\n5 — всё сразу")
    habit_choice = input("Введите цифру: ").strip()

    habit_map = {
        "1": "ничего",
        "2": "курение",
        "3": "алкоголь",
        "4": "энергетики",
        "5": "всё сразу"
    }
    habits = habit_map.get(habit_choice, "ничего")

    age_group = get_age_group(age)

    story = generate_life_story(name, age_group, education, habits, gender)
    print("\n" + story)


if __name__ == "__main__":
    main()