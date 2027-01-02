import platform
import sys
from datetime import datetime

import psutil

VERSION = "0.1"


def show_banner(text: str) -> None:
    print("=" * 30)
    print(text.center(30))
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
    print("/system     Показать характеристики системы")


def show_profile(name: str, age: int, city: str) -> None:
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Город: {city}")


def show_time() -> None:
    now = datetime.now()
    print(f"Текущее время: {now:%H:%M:%S}")
    print(f"Сегодняшняя дата: {now:%d.%m.%Y}")


def show_new_year_countdown() -> None:
    now = datetime.now()
    new_year = datetime(now.year + 1, 1, 1)
    remaining = new_year - now

    print("До Нового года осталось:")
    print()
    print(f"Дней: {remaining.days}")
    print(f"Часов: {remaining.seconds // 3600}")
    print(f"Минут: {(remaining.seconds % 3600) // 60}")
    print(f"Секунд: {remaining.seconds % 60}")


def bytes_to_gib(value: int) -> float:
    return value / 1024**3


def show_system() -> None:
    memory = psutil.virtual_memory()


    show_banner("SYSTEM INFORMATION")
    print()
    print(f"OS: {get_os_name()}")
    print(f"Architecture: {platform.machine()}")
    print(f"CPU: {platform.processor()}")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Logical processors: {psutil.cpu_count()}")
    print()
    print(f"Total RAM: {bytes_to_gib(memory.total):.2f} GiB")
    print(f"Available RAM: {bytes_to_gib(memory.available):.2f} GiB")
    print()
    print(f"Python version: {platform.python_version()}")
    print()
    print("=" * 30)


def get_os_name() -> str:
    system = platform.system()
    release = platform.release()

    if system == "Windows" and release == "10":
        version = sys.getwindowsversion()

        if version.product_type == 1 and version.build >= 22000:
            release = "11"

    return f"{system} {release}"


command_count = 0

show_banner(f"Aurora v{VERSION}")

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
        show_banner(f"Aurora v{VERSION}")
    elif command == "/age":
        future_age = age + 10
        print(f"Через 10 лет тебе будет {future_age}")
    elif command == "/system":
        show_system()
    elif command == "/newyear":
        show_new_year_countdown()
    elif command == "/exit":
        print(f"До свидания, {name}!")
        break
    else:
        print("Неизвестная команда, попробуйте /help")
