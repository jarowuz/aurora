from datetime import datetime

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


def greet_user(name: str, hour: int) -> None:
    if 0 <= hour < 6:
        print(f"Доброй ночи, {name}!")
    elif 6 <= hour < 12:
        print(f"Доброе утро, {name}!")
    elif 12 <= hour < 18:
        print(f"Добрый день, {name}!")
    elif 18 <= hour < 24:
        print(f"Добрый вечер, {name}!")


def show_help() -> None:
    print("/help       Список команд")
    print("/stats      Количество выполненных команд")
    print("/profile    Профиль пользователя")
    print("/version    Версия приложения")
    print("/age        Возраст через 10 лет")
    print("/exit       Завершение работы")
    print("/time       Показать дату и время")
    print("/newyear    Показать время до Нового года")


def show_profile(name: str, age: int, city: str) -> None:
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Город: {city}")


def show_time() -> None:
    now = datetime.now()
    print(f"Текущее время: {now:%H:%M:%S}")
    print(f"Сегодняшняя дата: {now:%d.%m.%Y}")


def show_new_year_countdown()-> None:
    now = datetime.now()
    new_year = datetime(now.year + 1, 1, 1)
    remaining = new_year - now

    print("До Нового года осталось:")
    print()
    print(f"Дней: {remaining.days}")
    print(f"Часов: {remaining.seconds // 3600}")
    print(f"Минут: {(remaining.seconds % 3600) // 60}")
    print(f"Секунд: {remaining.seconds % 60}")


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
greet_user(name, datetime.now().hour)
print()

while True:
    command = input("AURORA > ").strip().lower()
    print()

    if not command:
        continue
    command_count += 1

    if command == "/stats":
        print(f"Выполнено команд: {command_count}")
    elif command == "/help":
        show_help()
    elif command == "/time":
        show_time()
    elif command == "/profile":
        show_profile(name, age, city)
    elif command == "/version":
        show_banner()
    elif command == "/age":
        future_age = age + 10
        print(f"Через 10 лет тебе будет {future_age}")
    elif command == "/newyear":
        show_new_year_countdown()
    elif command == "/exit":
        print(f"До свидания, {name}!")
        break
    else:
        print("Неизвестная команда, попробуйте /help")
