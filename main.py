from functions import data
from functions import modyfikacja 
from functions import wyszukiwanie
from functions import statystyki 
import os
import time 
def program_menu()->None:
        print(
    """
=========================================================================
            podaj oryginalanalna nazwe tego horroru tutaj
=========================================================================
                        mam juz nazwe nawet
=========================================================================
        IZRAELSKI SYSTEM SZPIEGOWANIA I OCENIANIA 30000000000
=========================================================================
[ w ] Dodaj ucznia   [ r ] Wyswietl kazdego   [ e ] Wyjscie z programu
------------------------------- opcje szukania tu ----------------------------
[ 1 ] Znajdz ucznia po ID
[ 2 ] Znajdz uczniów po imieniu
[ 7 ] zobacz slepaku czy istnieje uczeń
[ 8 ] Wyswietl profil ucznia
[ 10 ] Policz uczniow bez imiennych
----------------------------- modyfikowanie tu -------------------------------
[ 0 ] Dodaj lub usun ocene
[ 3 ] Usun ucznia po ID
[ 4 ] Zmien imie ucznia po ID
[ 5 ] Zmien nazwisko ucznia po ID
[ 6 ] Zmien date urodzenia ucznia po ID
---------------------------------- staty tu ---------------------------
[ 9 ] Liczba wszystkich uczniow
[ 11 ] Srednia z matematyki jednego ucznia
[ 12 ] Srednia z polskiego jednego ucznia
[ 13 ] Srednia z angielskiego jednego ucznia
[ 14 ] Srednia ogólna jednego ucznia
[ 15 ] Najlepszy uczen z wybranego przedmiotu
[ 16 ] Srednia z wybranego przedmiotu dla wszystkich uczniow
=========================================================================
Wybierz opcje:
    """)

def main(): 
    loaded_data:list[dict] = data.read_data()
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        program_menu()
        inp = input().lower().strip()
        os.system("cls" if os.name == "nt" else "clear")
        
        if inp == "e":
            print("The program has finished running")
            data.save_data(loaded_data)
            break

        elif inp == "w":
            new_user = data.add_new_user(loaded_data)
            loaded_data.append(new_user)
            data.save_data(loaded_data)
            print("Uczen zostal dodany! brawo")
            qwerty= input("Nacisnij Enter by kontynuowac.")
            time.sleep(0.5)

        elif inp == "r":
            data.print_all_data(loaded_data)
            qwerty= input("Nacisnij Enter by kontynuowac.")
            time.sleep(0.5)

        elif inp == "0":
            modyfikacja.add_or_remove_grades(loaded_data)
            data.save_data(loaded_data)
            qwerty= input("Nacisnij Enter by kontynuowac.")
            time.sleep(0.5)

        elif inp == "1":
            user_input = input("Podaj ID ucznia: ").strip()
            try:
                searched_id = int(user_input)
                result = wyszukiwanie.find_user_by_id(loaded_data, searched_id)

                if result is not None:
                    print("Znaleziono ucznia:")
                    wyszukiwanie.show_one_user(result) # Podmieniłem print(result) na Twoją fajną funkcję żeby było czytelnie
                else:
                    print("Nie ma ucznia o takim ID.")

            except ValueError:
                print("Prosze podac poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac.")
            time.sleep(0.5)

        elif inp == "2":
            name = input("Podaj imie ucznia: ").strip()
            users_list = wyszukiwanie.find_users_by_name(loaded_data, name)

            if len(users_list) > 0:
                 for user in users_list:
                    wyszukiwanie.show_one_user(user)
                    time.sleep(0.5)
            else:
                print("Nie znaleziono uczniów o takim imieniu.")
            qwerty= input("Naciśnij Enter by kontynuować.")
            time.sleep(0.5)

        elif inp == "3":
            user_input = input("Podaj ID ucznia do usunięcia:").strip()

            try:
                user_id = int(user_input)
                deleted = modyfikacja.delete_user_by_id(loaded_data, user_id)

                if deleted:
                    print("Uczeń został usunięty.")
                    data.save_data(loaded_data)
                else:
                    print("Nie znaleziono ucznia o takim ID.")

            except ValueError:
                print("Prosze podac poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac.")
            time.sleep(0.5)

        elif inp == "4":
            user_input = input("Podaj ID ucznia: ").strip()
            new_name = input("Podaj nowe imie: ").strip()

            try:
                user_id = int(user_input)
                updated = modyfikacja.update_user_name(loaded_data, user_id, new_name)

                if updated:
                    print("Imie ucznia zostało zaktualizowane.")
                    data.save_data(loaded_data)
                else:
                    print("Nie znaleziono ucznia o takim ID.")

            except ValueError:
                print("Prosze podac poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "5":
            user_input = input("Podaj ID ucznia:").strip()
            new_surname = input("Podaj nowe nazwisko: ").strip()

            try:
                user_id = int(user_input)
                updated = modyfikacja.update_user_surname(loaded_data, user_id, new_surname)

                if updated:
                    print("Nazwisko ucznia zostalo zaktualizowane.")
                    data.save_data(loaded_data)
                else:
                    print("Nie znaleziono ucznia o takim ID.")

            except ValueError:
                print("Prosze podaj poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "6":
            user_input = input("Podaj ID ucznia: ").strip()
            new_birth_date = input("Podaj nowa date urodzenia (dd.mm.rrrr), chlop co maszyne czasu wynalazl: ").strip()

            try:
                user_id = int(user_input)
                updated = modyfikacja.update_user_birth_date(loaded_data, user_id, new_birth_date)

                if updated:
                    print("Data urodzenia ucznia została zaktualizowana.")
                    data.save_data(loaded_data)
                else:
                    print("Nie udało sie zaktualizowac daty (zły format lub brak ID), co zes wpisal tym razem")

            except ValueError:
                pass
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "7":
            name = input("Podaj imie: ").strip()
            surname = input("Podaj nazwisko:").strip()

            taken = wyszukiwanie.is_name_taken(loaded_data, name, surname)

            if taken:
                print("Uczen o takim imieniu i nazwisku już istnieje, no to co kurcze klopot")
            else:
                print("Nie ma takiego ucznia w bazie.")
            qwerty= input("Naciśnij Enter by kontynuować...")
            time.sleep(0.5)

        elif inp == "8":
            user_input = input("Podaj ID ucznia:").strip()

            try:
                searched_id = int(user_input)
                result = wyszukiwanie.find_user_by_id(loaded_data, searched_id)

                if result is not None:
                    wyszukiwanie.show_one_user(result)
                else:
                    print("Nie ma ucznia o takim ID.")

            except ValueError:
                    print("Prosze podac poprawna liczbe jako ID, no sprobuj przynajmniej")
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)    

        elif inp == "9":
            statystyki.count_all_users(loaded_data)
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "10":
            result = wyszukiwanie.count_users_with_missing_name(loaded_data)
            print(f"Liczba uczniow bez imienia: {result}")
            qwerty= input(f"Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "11":
            user_input = input("Podaj ID ucznia:").strip()

            try:
                user_id = int(user_input)
                user = wyszukiwanie.find_user_by_id(loaded_data, user_id)

                if user is not None:
                    avg = statystyki.average_math_for_user(user)

                    if avg is not None:
                        print(f"Średnia z matematyki: {avg}")
                    else:
                        print("Uczen ni ma ocen z matematyki.")
                else:
                    print("Nie ma uzytkownika o takim ID, ni ma to jak zle wpisac id co nie?")

            except ValueError:
                print("Prosze podac poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)

        elif inp == "12":
            user_input = input("Podaj ID uzytkownika: ").strip()

            try:
                user_id = int(user_input)
                user = wyszukiwanie.find_user_by_id(loaded_data, user_id)

                if user is not None:
                    avg = statystyki.average_polish_for_user(user)

                    if avg is not None:
                        print(f"Srednia z jezyka polskiego: {avg}")
                    else:
                        print("Uzytkownik ni ma ocen z jezyka polskiego.")
                else:
                    print("Ni ma uzytkownika o takim ID.")

            except ValueError:
                print("Prosze podaj poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac..")

            time.sleep(0.5)

        elif inp == "13":
            user_input = input("Podaj ID uzytkownika: ").strip()

            try:
                user_id = int(user_input)
                user = wyszukiwanie.find_user_by_id(loaded_data, user_id)

                if user is not None:
                    avg = statystyki.average_english_for_user(user)

                    if avg is not None:
                        print(f"Srednia z jezyka angielskiego: {avg}")
                    else:
                        print("Uzytkownik nie ma ocen z jezyka angielskiego.")
                else:
                    print("Nie ma uzytkownika o takim ID, no to zes wyklikal")

            except ValueError:
                print("Prosze podać poprawna liczbe jako ID, to ni moze byc takie trudne chyba")
            qwerty= input("Naciśnij Enter by kontynuować...")
            time.sleep(0.5)

        elif inp == "14":  
            user_input = input("Podaj ID użytkownika, zachowaj spokoj to tylko kilkanascie cyferek").strip()

            try:
                user_id = int(user_input)
                user = wyszukiwanie.find_user_by_id(loaded_data, user_id)

                if user is not None:
                    avg = statystyki.overall_average_for_user(user)

                    if avg is not None:
                        print(f"Srednia ze wszystkich ocen: {avg}")
                    else:
                        print("Użytkownik nie ma żadnych ocen, chyba moze miec maly problem")
                else:
                    print("Nie ma użytkownika o takim ID, o cos zes chyba zle wyklikal")

            except ValueError:
                print("kolego zloty, podaj  poprawna liczbe jako ID.")
            qwerty= input("Nacisnij Enter by kontynuowac, takie trudne to ni moze byc")
            time.sleep(0.5)

        elif inp == "15":
            subject = input("Podaj przedmiot (matematyka / polski / angielski):").strip().lower()
            user = statystyki.best_student_in_subject(loaded_data, subject)

            if user is not None:
                print("Najlepszy uczen w wybranym przedmiocie:")
                wyszukiwanie.show_one_user(user)
                print('sciagal zapewne wszystko')
            else:
                print("Nie znaleziono ucznia lub podano zły przedmiot, co zes panie zrobil")
            qwerty= input("Nacisnij Enter by kontynuować")
            time.sleep(0.5)

        elif inp == "16":
            subject = input("Podaj przedmiot (matematyka / polski / angielski): ").strip().lower()
            avg = statystyki.subject_average_for_all_users(loaded_data, subject)

            if avg is not None:
                print(f"Srednia z przedmiotu dla wszystkich użytkowników: {avg}")
            else:
                print("Nie znaleziono ocen albo podano zły przedmiot, chlopie co zes zrobil")
            qwerty= input("Nacisnij Enter by kontynuowac...")
            time.sleep(0.5)
        else:
            os.system("cls" if os.name == "nt" else "clear")
            print("Ni ma takiego polecenia, cos zes chyba zesral")
            time.sleep(2)


if __name__ == "__main__":
    main()