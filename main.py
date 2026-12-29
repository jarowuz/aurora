VERSION = "0.1"
command_count = 0
print("=" * 30)
print(f"AURORA v{VERSION}".center(30))
print("=" * 30)
print()
print("System initialized successfully.")
print()
name = input("Как тебя зовут? ")
age = input("Сколько тебе лет? ")
city = input("В каком городе ты живёшь? ")
print()
print(f"Добро пожаловать, {name}!")
print()
while True:
    command = input("AURORA > ").strip().lower()
    print()
    if not command:
        continue
    command_count += 1
    if command == "/stats":
        print(f"Выполнено команд : {command_count}")
    elif command == "/help":
        print("/help       Список команд")
        print("/stats      Количество выполненных команд")
        print("/profile    Профиль пользователя")
        print("/version    Версия приложения")
        print("/age        Возраст через 10 лет")
        print("/exit       Завершение работы")
    elif command == "/profile":
        print(f"Имя: {name}")
        print(f"Возраст: {age}")
        print(f"Город: {city}")
    elif command == "/version":
        print("=" * 30)
        print(f"AURORA v{VERSION}".center(30))
        print("=" * 30)
    elif command == "/age":
        future_age = int(age) + 10
        print(f"Через 10 лет тебе будет {future_age}")
    elif command == "/exit":
        print(f"До свидания, {name}!")
        break
    else:
        print("Неизвестная команда, попробуйте /help")