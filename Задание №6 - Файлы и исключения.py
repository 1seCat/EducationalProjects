import csv


def read_csv(file_name):
    data = []
    with open(file_name, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                # Преобразуем числовые значения
                row['price'] = float(row['price'])
                row['area'] = float(row['area'])
                data.append(row)
            except ValueError:
                print("Ошибка преобразования числовых значений")
    return data


def analyze_prices(data):
    if not data:
        return {}

    total_price = 0
    max_price = float('-inf')
    min_price = float('inf')

    # Словарь для подсчета средней площади
    area_stats = {}

    for row in data:
        price = row['price']
        area = row['area']
        furnishing = row['furnishingstatus']

        total_price += price

        if price > max_price:
            max_price = price

        if price < min_price:
            min_price = price

        # Собираем статистику по площади
        if furnishing not in area_stats:
            area_stats[furnishing] = {'total_area': 0, 'count': 0}

        area_stats[furnishing]['total_area'] += area
        area_stats[furnishing]['count'] += 1

    avg_price = total_price / len(data)
    above_avg = sum(1 for row in data if row['price'] > avg_price)

    # Рассчитываем среднюю площадь
    avg_areas = {
        status: stats['total_area'] / stats['count']
        for status, stats in area_stats.items()
    }

    return {
        'avg_price': avg_price,
        'min_price': min_price,
        'max_price': max_price,
        'above_avg': above_avg,
        'avg_areas': avg_areas
    }


def main():
    try:
        data = read_csv('house-price-parquet.csv')
        results = analyze_prices(data)

        print("Анализ цен на жильё:")
        print(f"\nСредняя цена: {results['avg_price']:.2f} руб.")
        print(f"Минимальная цена: {results['min_price']:.2f} руб.")
        print(f"Максимальная цена: {results['max_price']:.2f} руб.")
        print(f"\nДомов дороже средней цены: {results['above_avg']}")

        print("\nСредняя площадь по уровню меблировки:")
        for status, area in results['avg_areas'].items():
            print(f"{status}: {area:.2f} кв.м")

    except FileNotFoundError:
        print("Файл не найден")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
