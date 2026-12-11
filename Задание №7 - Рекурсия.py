def find_routes(n):
    all_routes = []

    def find_path(current, path):
        if current == n:
            all_routes.append(path.copy())
            return
        if current > n:
            return

        if current + 1 <= n:
            path.append(current + 1)
            find_path(current + 1, path)
            path.pop()

        if current + 2 <= n:
            path.append(current + 2)
            find_path(current + 2, path)
            path.pop()

    find_path(0, [0])
    return all_routes


def main():
    try:
        n = int(input("Введите длину коридора (индекс последней ячейки): "))
        if n < 0:
            print("Длина коридора должна быть неотрицательной")
            return

        routes = find_routes(n)

        print(f"\nВсего найдено маршрутов: {len(routes)}")
        print("\nВсе возможные маршруты:")
        for i, route in enumerate(routes, 1):
            print(f"Маршрут {i}: {' → '.join(map(str, route))}")

    except ValueError:
        print("Ошибка: введите целое число")


if __name__ == "__main__":
    main()
