def main():
    while True:
        try:
            n = int(input("Введите количество студентов в группе: "))
            if n <= 0:
                print("Количество студентов должно быть положительным числом. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число.")

    grades = []

    for i in range(n):
        while True:
            try:
                grade = float(input(f"Введите оценку студента №{i + 1} (от 0 до 100): "))
                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                else:
                    print("Оценка должна быть в диапазоне от 0 до 100. Попробуйте снова.")
            except ValueError:
                print("Ошибка: введите числовое значение.")

    # Расчёты
    average_grade = sum(grades) / len(grades)
    excellent_count = sum(1 for g in grades if g >= 85)
    failed_count = sum(1 for g in grades if g < 52)
    max_grade = max(grades)
    min_grade = min(grades)

    # Вывод результатов
    print("\n--- Результаты ---")
    print(f"Средняя оценка по группе: {average_grade:.2f}")
    print(f"Количество отличников (оценка ≥ 85): {excellent_count}")
    print(f"Количество студентов, не сдавших предмет (оценка < 52): {failed_count}")
    print(f"Максимальная оценка: {max_grade}")
    print(f"Минимальная оценка: {min_grade}")


if __name__ == "__main__":
    main()


