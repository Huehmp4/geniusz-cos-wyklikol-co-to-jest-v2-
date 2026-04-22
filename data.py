import json
from random import randint

def save_data(data):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def read_data():
    with open("data.json", "r", encoding="utf-8") as file:
        return json.load(file)

def print_all_data(data:list[dict]):
    for el in data:
        print("============================================================")
        for k,v in el.items():
            print(f"{k} ----- {v}")

def generate_unique_id(data: list[dict]) -> int:
    lst_id = []
    for user in data:
        lst_id.append(user.get("id"))
    new_id = randint(1, 1000000)
    while new_id in lst_id:
        new_id = randint(1, 1000000)
    return new_id

def add_new_user(data: list[dict])-> dict:
    return {
        "id": generate_unique_id(data),
        "name": input("Enter name:").strip().lower() or None,
        "surname":input("Enter surname:").strip().lower() or None,
        "date of birth":input("date of birth:").strip().lower() or None,
        "grades mathematics": [],
        "grades polish": [], 
        "grades english":[]        
    }