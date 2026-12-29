VERSION = "0.1"
command_count = 0

print("=" * 30)
print(f"AURORA v{VERSION}".center(30))
print("=" * 30)

print()
print("System initialized successfully.")
print()


while True:
    name = input("Как тебя зовут? ").strip()

    if name:
        break

    print("Ошибка! Имя не может быть пустым.")
while True:
    try:
        age = int(input("Сколько тебе лет? "))
    except ValueError:
        print("Ошибка! Введите целое число.")
        continue

    if 1 <= age <= 120:
        break

    print("Возраст должен быть от 1 до 120 лет.")
while True:
    city = input("В каком городе ты живёшь? ").strip()

    if city:
        break

    print("Ошибка! Город не может быть пустым.")

        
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
        future_age = age + 10
        print(f"Через 10 лет тебе будет {future_age}")
    elif command == "/exit":
        print(f"До свидания, {name}!")
        break
    else:
        print("Неизвестная команда, попробуйте /help")