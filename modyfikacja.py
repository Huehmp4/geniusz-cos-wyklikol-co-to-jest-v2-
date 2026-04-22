from datetime import datetime

def add_or_remove_grades(data:list[dict]) -> None:
    try:
        user_input = input("Podaj ID uzytkownika:")
        user_id = int(user_input)
    except ValueError:
        print("ej bo cos zle wyklikales, aaaa juz wiem co wyklikales. ID musi byc liczba całkowita, geniuszu. ")
        return 

    user = None
    for el in data:
        if el.get("id") == user_id:
            user = el
            break

    if user is None:
        print("Nie ma użytkownika o takim ID.")
        return

    print("1 - dodaj ocene")
    print("2 - usun ocene")
    opcja = input("Wybierz opcje:").strip()

    przedmiot = input("Podaj przedmiot (matematyka / polski / angielski):").strip().lower()

    if przedmiot == "matematyka":
        key = "grades mathematics"
    elif przedmiot == "polski":
        key = "grades polish"
    elif przedmiot == "angielski":
        key = "grades english"
    else:
        print("Niepoprawny przedmiot.")
        return

    if opcja == "1":
        try:
            grade = int(input("Podaj ocene do dodania: "))
            if grade in [1, 2, 3, 4, 5, 6]:
                user[key].append(grade)
                print("Ocena została dodana.")
            else:
                print('panie zla ocene wpisol')
                pass
        except ValueError:
            print("Dobra co zes teraz zepsul. aaa juz wiem. Ocena musi byc z zakresu od 1 do 6 i musi być całkowita")

    elif opcja == "2":
        try:
            grade = int(input("Podaj ocene do usunięcia: "))

            if grade not in [1, 2, 3, 4, 5, 6]:
                print(f"wzioles cos wyklikoles znowu. wiem juz nawet co: Mozna podac tylko ocene od 1 do 6 a ty dales {grade}, skad ci sie to wogule wzielo? ")
                return

            if grade in user[key]:
                user[key].remove(grade)
                print("Ocena zostala usunieta.")
            else:
                print("Nie ma takiej oceny.")
        except ValueError:
            print(" jest to bardzo mozliwe ze jestes powodem czemu ja stworzylem taki blad: Ocena musi byc z zakresu od 1 do 6 i musi byc calkowita")

    else:
        print("Niepoprawna opcja.")

def delete_user_by_id(data: list[dict], user_id: int) -> bool:
    for user in data:
        if user.get("id") == user_id:
            data.remove(user)
            return True
    return False

def update_user_name(data: list[dict], user_id: int, new_name: str) -> bool:
    for user in data:
        if user.get("id") == user_id:
            user["name"] = new_name
            return True
    return False

def update_user_surname(data: list[dict], user_id: int, new_surname: str) -> bool:
    for user in data:
        if user.get("id") == user_id:
            user["surname"] = new_surname
            return True
    return False

def update_user_birth_date(data: list[dict], user_id: int, new_birth_date: str) -> bool:
    try:
        datetime.strptime(new_birth_date, "%d.%m.%Y")
    except ValueError:
        print("te no sluchaj, oceny to ja rozumiem jeszcze w miare ale zrobic blad z data? serio?  Data musi być w formacie dd.mm.rrrr (np. 01.12.2005), geniuszu")
        return False

    for user in data:
        if user.get("id") == user_id:
            user["date of birth"] = new_birth_date
            return True
            
    return False