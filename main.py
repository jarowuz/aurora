VERSION = "0.1"


def show_banner() -> None:
    print("=" * 30)
    print(f"AURORA v{VERSION}".center(30))
    print("=" * 30)


def get_user_input(question: str, error: str) -> str:
    while True:
        result = input(question).strip()
        if result:
            return result

        print(error)


def get_age() -> int:
    while True:
        try:
            age = int(input("Сколько тебе лет? "))
        except ValueError:
            print("Ошибка! Введите целое число.")
            continue

        if 1 <= age <= 120:
            return age

        print("Возраст должен быть от 1 до 120 лет.")


def show_help() -> None:
    print("/help       Список команд")
    print("/stats      Количество выполненных команд")
    print("/profile    Профиль пользователя")
    print("/version    Версия приложения")
    print("/age        Возраст через 10 лет")
    print("/exit       Завершение работы")


def show_profile(name: str, age: int, city: str) -> None:
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Город: {city}")


command_count = 0

show_banner()

print()
print("System initialized successfully.")
print()

name = get_user_input("Как тебя зовут? ", "Ошибка! Имя не может быть пустым.")

age = get_age()

city = get_user_input(
    "В каком городе ты живёшь? ", "Ошибка! Город не может быть пустым."
)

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
        print(f"Выполнено команд :{command_count}")
    elif command == "/help":
        show_help()
    elif command == "/profile":
        show_profile(name, age, city)
    elif command == "/version":
        show_banner()
    elif command == "/age":
        future_age = age + 10
        print(f"Через 10 лет тебе будет {future_age}")
    elif command == "/exit":
        print(f"До свидания, {name}!")
        break
    else:
        print("Неизвестная команда, попробуйте /help")
