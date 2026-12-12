phone_book = {
    "Иван": "+7 900 111-22-33",
    "Мария": "+7 901 222-33-44",
    "Алексей": "+7 902 333-44-55",
    "Ольга": "+7 903 444-55-66"
}

while True:
    print("\n1 - Показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    choice = input("Выберите действие: ")

    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")

    elif choice == "2":
        name = input("Введите имя: ")
        if name in phone_book:
            print("Контакт с таким именем уже существует!")
        else:
            phone = input("Введите телефон: ")
            phone_book[name] = phone
            print(f"Контакт '{name}' добавлен.")

    elif choice == "3":
        name = input("Введите имя: ")
        if name in phone_book:
            del phone_book[name]
            print(f"Контакт '{name}' удалён.")
        else:
            print("Такого контакта не существует!")

    elif choice == "4":
        print("До встречи!")
        exit()

    else:
        print("Неверный пункт меню, попробуйте ещё раз.")
