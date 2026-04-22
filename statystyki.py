
def count_all_users(data:list[dict]):                     
        liczba_ucziow: int = len(data)
        print(f"Ilosc wszystkich uczniow w tutaj: {liczba_ucziow}")

def average_math_for_user(user:dict) -> float | None:
    grades = user.get("grades mathematics", [])
    if len(grades) == 0:
        return None
    srednia=(sum(grades) / len(grades))
    return round(srednia,2)

def average_polish_for_user(user:dict) -> float | None:
    grades = user.get("grades polish", [])
    if len(grades) == 0:
        return None
    srednia= sum(grades) / len(grades)
    return round(srednia,2)

def average_english_for_user(user:dict) -> float | None:
    grades = user.get("grades english", [])

    if len(grades) == 0:
        return None
    srednia= sum(grades) / len(grades)
    return round(srednia,2)

def overall_average_for_user(user:dict) -> float | None:
    math_grades = user.get("grades mathematics", [])
    polish_grades = user.get("grades polish", [])
    english_grades = user.get("grades english", [])

    all_grades = math_grades + polish_grades + english_grades

    if len(all_grades) == 0:
        return None
    ogolna= sum(all_grades) / len(all_grades)
    return round(ogolna,2)

def best_student_in_subject(data:list[dict], subject:str) -> dict | None:
    if subject == "matematyka":
        key = "grades mathematics"
    elif subject == "polski":
        key = "grades polish"
    elif subject == "angielski":
        key = "grades english"
    else:
        return None

    best_user = None
    best_avg = -1

    for el in data:
        grades = el.get(key, [])

        if len(grades) > 0:
            avg = sum(grades) / len(grades)

            if avg > best_avg:
                best_avg = avg
                best_user = el

    return best_user

def subject_average_for_all_users(data:list[dict], subject:str) -> float | None:
    if subject == "matematyka":
        key = "grades mathematics"
    elif subject == "polski":
        key = "grades polish"
    elif subject == "angielski":
        key = "grades english"
    else:
        return None

    all_grades = []

    for el in data:
        grades = el.get(key, [])
        all_grades += grades

    if len(all_grades) == 0:
        return None

    return sum(all_grades) / len(all_grades)