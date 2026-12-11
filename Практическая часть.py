import random
from datetime import datetime, timedelta

LOGS_FILE = "logs.txt"      # файл с логами посещений
REPORT_FILE = "report.txt"  # файл с результатами анализа

LOG_LINES = 60              # сколько записей лога генерировать (не менее 50)
LOG_YEAR = 2026             # логи генерируются за один месяц —
LOG_MONTH = 11

USERS_COUNT = 20            # логины пользователей: user1 ... user20
PAGES = ["page_main", "page_about", "page_contacts", "page_news"]

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"  # формат даты и времени в записи лога


def generate_logs():
    """Генерирует записи лога за один месяц.

    Каждая запись — кортеж (дата и время, логин, страница).
    """
    month_start = datetime(LOG_YEAR, LOG_MONTH, 1)
    # В любом месяце не меньше 28 дней, поэтому через 31 день мы уже
    # в следующем месяце; day=1 даёт первое его число.
    next_month_start = (month_start + timedelta(days=31)).replace(day=1)
    seconds_in_month = int((next_month_start - month_start).total_seconds())

    logs = []
    for _ in range(LOG_LINES):
        moment = month_start + timedelta(seconds=random.randint(0, seconds_in_month - 1))
        user = f"user{random.randint(1, USERS_COUNT)}"
        page = random.choice(PAGES)
        logs.append((moment, user, page))

    logs.sort(key=lambda entry: entry[0])
    return logs


def save_logs(logs, file_name):
    with open(file_name, "w", encoding="utf-8") as file:
        for moment, user, page in logs:
            file.write(f"{moment.strftime(DATE_FORMAT)};{user};{page}\n")


def load_logs(file_name):
    logs = []
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            date_str, user, page = line.split(";")
            logs.append({
                "datetime": datetime.strptime(date_str, DATE_FORMAT),
                "user": user,
                "page": page,
            })
    return logs


def count_visits(logs, key):
    counts = {}
    for entry in logs:
        counts[entry[key]] = counts.get(entry[key], 0) + 1
    return counts


def user_number(user):
    return int(user[len("user"):])


def read_threshold():
    while True:
        try:
            n = int(input("Введите N: "))
            if n < 0:
                print("Число не должно быть отрицательным. Попробуйте снова.")
                continue
            return n
        except ValueError:
            print("Ошибка: введите целое число.")


def build_report(unique_users, top_pages, n, active_users):
    page_word = "страницы" if n == 1 else "страниц"
    active_list = ", ".join(active_users) if active_users else "не найдены"
    return (
        f"Уникальных пользователей: {unique_users}\n"
        f"\n"
        f"Самая популярная страница: {', '.join(top_pages)}\n"
        f"\n"
        f"Пользователи, посетившие более {n} {page_word}: {active_list}\n"
    )


def main():
    save_logs(generate_logs(), LOGS_FILE)
    logs = load_logs(LOGS_FILE)
    user_counts = count_visits(logs, "user")
    page_counts = count_visits(logs, "page")
    max_visits = max(page_counts.values())
    top_pages = sorted(page for page, visits in page_counts.items() if visits == max_visits)
    n = read_threshold()
    active_users = [user for user, visits in user_counts.items() if visits > n]
    active_users.sort(key=user_number)  # по номеру: user2 раньше user10
    report = build_report(len(user_counts), top_pages, n, active_users)
    print()
    print(report, end="")
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)
    print("\nРезультат сохранён в report.txt")


if __name__ == "__main__":
    main()
