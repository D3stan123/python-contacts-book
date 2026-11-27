

contacts = {}



try:
    with open("contacts.txt", "r", encoding="utf-8") as file:
        for line in file:
            try:
                name, number = line.strip().split(":")
                if not name or not number:
                    continue               
                contacts[name] = number
            except ValueError:
                continue
except FileNotFoundError:
    pass


def save_contacts(contacts):
    with open("contacts.txt", "w", encoding="utf-8") as file:
        for name,number in contacts.items():
            file.write(f"{name}:{number}\n")


def find_contact(contacts, name):
    for contact_name, number in contacts.items():
        if name.casefold() == contact_name.casefold():
            return number
    return "Контакт не найден"


def delete_contact(contacts, name):
    for contact_name, number in contacts.items():
          if name.casefold() == contact_name.casefold():
            del contacts[contact_name]
            return "Контакт удалён"
    return "Контакт не найден"


def edit_contact(contacts, name, new_number):
    for contact_name, number in contacts.items():
            if name.casefold() == contact_name.casefold():
                contacts[contact_name] = new_number
                return "Номер обновлён"
    return "Контакт не найден"


def is_valid_number(number):
    if number.startswith("+"):
        return number[1:].isdigit() and len(number[1:]) == 11
    else:
        return number.isdigit() and len(number) == 11


def contact_exists(contacts, name):
    for contact_name in contacts:
        if name.casefold() == contact_name.casefold():
            return True
    return False

        
while True:
    choice = input("Что сделать? (1 - найти, 2 - добавить, 3 - выход, 4 - удалить, 5 - изменить номер): ")
    if choice == "1":
        name = input("Введите имя: ").strip()
        if not name:
            print("Имя не может быть пустым")
        else:
            print(find_contact(contacts, name))
    elif choice == "2":
        name = input("Введите имя: ").strip()
        number = input("Введите номер: ").strip()
        if not name:
            print("Имя не может быть пустым")
        elif not number:
            print("Номер не может быть пустым")
        elif not is_valid_number(number):
            print("Некорректный номер")
        elif contact_exists(contacts, name):
            print("Такой контакт уже существует")
        else:
            contacts[name] = number
            save_contacts(contacts)
            print("Контакт добавлен")
    elif choice == "3":
        break
    elif choice == "4":
        name = input("Введите имя: ").strip()
        if not name:
            print("Имя не может быть пустым")
        else:
            result = delete_contact(contacts, name)
            print(result)
        if result == "Контакт удалён":
            save_contacts(contacts)    
        result = delete_contact(contacts,name)
        print(result)
        if result == "Контакт удалён":
            save_contacts(contacts)
    elif choice == "5":
        name = input("Введите имя: ").strip()
        new_number = input("Введите новый номер: ").strip()
        if not name:
            print("Имя не может быть пустым")
        elif not new_number:
            print("Номер не может быть пустым")
        elif not is_valid_number(new_number):
            print("Некорректный номер")
        else:
            result = edit_contact(contacts, name, new_number)
            print(result)
            if result == "Номер обновлён":
                save_contacts(contacts)

    else:
        print("Неверный выбор, введите 1, 2, 3, 4 или 5")

