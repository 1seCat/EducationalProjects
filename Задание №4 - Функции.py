def calculate_travel_time(distance_km, speed_kmh):
    if speed_kmh == 0:
        return 0.0
    time = distance_km / speed_kmh
    return round(time, 1)


def calculate_fuel_needed(distance_km, fuel_per_100km):
    fuel_needed = (distance_km / 100) * fuel_per_100km
    return fuel_needed


def calculate_fuel_cost(fuel_needed, price_per_liter):
    cost = fuel_needed * price_per_liter
    return cost


def print_route_summary(start_city, end_city, distance_km, time_hours,
                        fuel_liters, fuel_cost):
    print("\n" + "=" * 45)
    print("️ИТОГОВАЯ СВОДКА МАРШРУТА")
    print("=" * 45)
    print(f" Старт:          {start_city}")
    print(f" Финиш:          {end_city}")
    print(f" Расстояние:      {distance_km:.1f} км")
    print(f"️ Время в пути:   {time_hours} ч")
    print(f" Топливо:         {fuel_liters:.1f} л")
    print(f" Стоимость топлива: {fuel_cost:.2f} ₽")
    print("=" * 45 + "\n")


def main():
    start_city = input("Введите название стартового города: ").strip()
    end_city = input("Введите название финального города: ").strip()

    while True:
        try:
            distance_km = float(input("Введите общее расстояние маршрута (км): "))
            if distance_km < 0:
                print("Расстояние не может быть отрицательным. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите числовое значение расстояния.")

    while True:
        try:
            speed_kmh = float(input("Введите среднюю скорость движения (км/ч): "))
            if speed_kmh <= 0:
                print("Скорость должна быть больше нуля. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите числовое значение скорости.")

    while True:
        try:
            fuel_per_100km = float(input("Введите расход топлива на 100 км (л): "))
            if fuel_per_100km < 0:
                print("Расход топлива не может быть отрицательным. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите числовое значение расхода топлива.")

    while True:
        try:
            price_per_liter = float(input("Введите цену топлива за литр (₽): "))
            if price_per_liter < 0:
                print("Цена не может быть отрицательной. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите числовое значение цены.")

    time_hours = calculate_travel_time(distance_km, speed_kmh)
    fuel_liters = calculate_fuel_needed(distance_km, fuel_per_100km)
    fuel_cost = calculate_fuel_cost(fuel_liters, price_per_liter)

    print_route_summary(
        start_city,
        end_city,
        distance_km,
        time_hours,
        fuel_liters,
        fuel_cost
    )


if __name__ == "__main__":
    main()
