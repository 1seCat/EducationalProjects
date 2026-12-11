def main():
    while True:
        try:
            num_players = int(input("Введите количество игроков: "))
            if num_players <= 0:
                print("Количество игроков должно быть больше нуля. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число.")

    players = []

    for i in range(num_players):
        name = input(f"Введите имя игрока №{i + 1}: ").strip()
        if not name:
            name = f"Игрок {i + 1}"

        total_score = 0
        for r in range(3):
            while True:
                try:
                    points = int(input(f"  Очки игрока {name} за раунд {r + 1} (целое число): "))
                    if points < 0:
                        print("Очки не могут быть отрицательными. Попробуйте снова.")
                        continue
                    total_score += points
                    break
                except ValueError:
                    print("Ошибка: введите целое число.")

        players.append({'name': name, 'score': total_score})

    print("\n--- Итоги игры ---")
    for p in players:
        print(f"{p['name']}: {p['score']} очков")

    winner = max(players, key=lambda x: x['score'])
    print(f"\n🏆 Победитель: {winner['name']} с {winner['score']} очками")

    average_score = sum(p['score'] for p in players) / len(players)
    print(f"📊 Средний балл по группе: {round(average_score)}")


if __name__ == "__main__":
    main()

