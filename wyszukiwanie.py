

def find_user_by_id(users_data: list[dict], user_id: int):
    for user in users_data:
        if user.get("id") == user_id:
            return user
    return None

def find_users_by_name(data: list[dict], name: str) -> list[dict]:
    found_users = []
    search_name = name.strip().lower()

    for el in data:
        database_name = el.get("name", "")
        if database_name is None:
            database_name = ""
        
        if database_name.lower() == search_name:
            found_users.append(el)

    return found_users

def is_name_taken(data: list[dict], name: str, surname: str) -> bool:
    for user in data:
        db_name = user.get("name")
        if db_name is None:
            db_name = ""
            
        db_surname = user.get("surname")
        if db_surname is None:
            db_surname = ""

        if db_name == name and db_surname == surname:
            return True
            
    return False

def show_one_user(user: dict) -> None:
    print(f"========================================")
    print(f"ID: {user.get('id')}")
    print(f"Imie: {user.get('name')}")
    print(f"Nazwisko: {user.get('surname')}")
    print(f"Data urodzenia: {user.get('date of birth')}")
    print(f"Oceny z matematyki: {user.get('grades mathematics')}")
    print(f"Oceny z polskiego:{user.get('grades polish')}")
    print(f"Oceny z angielskiego: {user.get('grades english')}")
    print("========================================")

def count_users_with_missing_name(data:list[dict]) -> int:
    count = 0
    for el in data:
        if el.get("name") is None or el.get("name") == "":
            count += 1
    return count