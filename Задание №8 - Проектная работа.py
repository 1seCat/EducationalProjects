
import json
import os
import random

SAVE_FILE = "save.json"
DUNGEON_LENGTH = 15


MONSTERS = [
    {"name": "Скелет-стражник",  "hp": 15, "attack": 4,  "exp_min": 10, "exp_max": 25},
    {"name": "Гоблин-мародёр",   "hp": 20, "attack": 5,  "exp_min": 15, "exp_max": 35},
    {"name": "Каменный голем",   "hp": 30, "attack": 7,  "exp_min": 25, "exp_max": 50},
    {"name": "Тень бездны",      "hp": 25, "attack": 8,  "exp_min": 30, "exp_max": 55},
]

BOSS = {"name": "Тёмный лорд Мортис", "hp": 90, "attack": 12,
        "exp_min": 100, "exp_max": 150}

GOOD_ARTIFACTS = [
    {"name": "Эликсир ярости", "stat": "attack",  "value": 2},
    {"name": "Щит света",      "stat": "defense", "value": 2},
    {"name": "Слеза феникса",  "stat": "healing", "value": 2},
]

CURSED_ARTIFACTS = [
    {"name": "Проклятое кольцо",  "stat": "attack",  "value": 1},
    {"name": "Треснувший амулет", "stat": "defense", "value": 11},
    {"name": "Шёпот бездны",      "stat": "healing", "value": 11},
]

STAT_NAMES = {"1": "attack", "2": "defense", "3": "healing"}
STAT_TITLES = {"attack": "Атака", "defense": "Защита", "healing": "Лечение"}



def get_choice(prompt, options):
    while True:
        answer = input(prompt).strip()
        if answer in options:
            return answer
        print(f"Введите один из вариантов: {', '.join(options)}")


def get_int(prompt, min_val, max_val):
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"Число должно быть от {min_val} до {max_val}.")
        except ValueError:
            print("Это не целое число. Попробуйте ещё раз.")

def create_hero(name):
    return {
        "name": name,
        "level": 1,
        "exp": 0,
        "exp_next": 15,
        "points": 0,
        "hp": 50,
        "max_hp": 50,
        "steps": 0,
        "stats": {"attack": 5, "defense": 3, "healing": 3},
        "inventory": [],          # список найденных артефактов
    }


def show_stats(hero):
    s = hero["stats"]
    print(f"Атака: {s['attack']} | Защита: {s['defense']} | Лечение: {s['healing']}")


def show_hero(hero):
    print(f"\n=== Герой: {hero['name']} ===")
    print(f"Уровень: {hero['level']} | Опыт: {hero['exp']}/{hero['exp_next']}")
    print(f"HP: {hero['hp']}/{hero['max_hp']} | Шагов пройдено: {hero['steps']}")
    show_stats(hero)
    if hero["inventory"]:
        print("Инвентарь:", ", ".join(hero["inventory"]))
    else:
        print("Инвентарь пуст.")


def spend_points(hero):
    """Распределение очков характеристик."""
    while hero["points"] > 0:
        print(f"\nУ вас есть {hero['points']} очко(ов) характеристик.")
        show_stats(hero)
        choice = get_choice(
            "Куда вложить? (1 — атака, 2 — защита, 3 — лечение, 0 — позже): ",
            ["1", "2", "3", "0"])
        if choice == "0":
            print("Очко оставлено на потом.")
            return
        stat = STAT_NAMES[choice]
        hero["stats"][stat] += 1
        hero["points"] -= 1
        print(f"{STAT_TITLES[stat]} повышена до {hero['stats'][stat]}!")


def gain_exp(hero, amount):
    print(f"✨ Получено {amount} опыта!")
    hero["exp"] += amount
    while hero["exp"] >= hero["exp_next"]:
        hero["exp"] -= hero["exp_next"]
        hero["level"] += 1
        hero["exp_next"] += 10 * hero["level"]
        hero["points"] += 1
        hero["max_hp"] += 10
        hero["hp"] = hero["max_hp"]
        print(f"🎉 Уровень {hero['level']}! +1 очко, максимальное HP +10. ")
    spend_points(hero)



def fight(hero, monster):
    print(f"\n⚔️  Бой: {monster['name']}!")
    enemy_hp = monster["hp"]
    while True:
        print(f"\nВаше HP: {hero['hp']}/{hero['max_hp']} | HP врага: {enemy_hp}")
        action = get_choice("Ваш ход (1 — атака, 2 — защита, 3 — лечение): ",
                            ["1", "2", "3"])
        guarding = False
        if action == "1":
            dmg = hero["stats"]["attack"] + random.randint(1, 3)
            enemy_hp -= dmg
            print(f"Вы нанесли {dmg} урона!")

        elif action == "2":
            guarding = True
            print("Вы встали в защитную стойку.")

        else:
            heal = hero["stats"]["healing"] + random.randint(1, 4)
            healed = min(hero["max_hp"] - hero["hp"], heal)
            hero["hp"] += healed
            print(f"Вы восстановили {healed} HP.")
        dmg = monster["attack"] + random.randint(0, 3)

        if guarding:
            dmg = dmg - hero["stats"]["defense"]
            if dmg <= 0:
                dmg=0
        hero["hp"] -= dmg
        print(f"{monster['name']} нанёс вам {dmg} урона!")

        if guarding and random.random() < 0.5:
            dmg = (hero["stats"]["attack"] + random.randint(1, 3))//2
            enemy_hp-=dmg
            print(f"Вы смогли контратаковать и нанесли {dmg} урона!")

        if enemy_hp <= 0:
            gain_exp(hero, (random.randint(monster["exp_min"], monster["exp_max"])))
            return True
        if hero["hp"] <= 0:
            return False


def monster_event(hero):
    monster = random.choice(MONSTERS)
    print(f"\n👹 Из тьмы выходит: {monster['name']}!")
    show_hero(hero)
    choice = get_choice("1 — драться, 2 — бежать (шанс 50/50): ", ["1", "2"])
    if choice == "2":
        if random.random() < 0.5:
            print("Вы успешно скрылись в темноте!")
            return True
        print("Побег не удался — придётся драться!")
    return fight(hero, monster)


def artifact_event(hero):
    if random.random() < 0.5:
        art = random.choice(GOOD_ARTIFACTS)
        hero["stats"][art["stat"]] += art["value"]
        hero["inventory"].append(art["name"])
        print(f"💎 Найден артефакт «{art['name']}»: {STAT_TITLES[art['stat']]} +{art['value']}.")
    else:
        art = random.choice(CURSED_ARTIFACTS)
        hero["stats"][art["stat"]] = max(1, hero["stats"][art["stat"]] + art["value"])
        hero["inventory"].append(art["name"])
        print(f"☠️ Проклятие! «{art['name']}»: {STAT_TITLES[art['stat']]} изменена на {art['value']}.")



def save_game(hero):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(hero, f, ensure_ascii=False, indent=4)
    print("💾 Игра сохранена.")


def load_game():
    if not os.path.exists(SAVE_FILE):
        print("⚠️ Сохранение не найдено — начните новую игру.")
        return None
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            hero = json.load(f)
        print("✅ Игра загружена.")
        show_hero(hero)
        return hero
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        print(f"⚠️ Файл сохранения повреждён ({e}). Начните новую игру.")
        return None


def dark_ending(hero):
    print(f"\n🌑 {hero['name']} пал в подземелье...")
    print("Тьма поглощает зал. Тёмный лорд смеётся.")
    print("КОНЦОВКА 1: ПАЛИНГ ПОРАЖЕНИЕ — но герои не сдаются. Вы начинаете заново.")
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)


def light_ending(hero):
    print(f"\n🌟 Тёмный лорд Мортис рассыпается в пепел!")
    print(f"{hero['name']} выходит из подземелья с(Level {hero['level']}).")
    print(f"Всего шагов пройдено: {hero['steps']}, уровень: {hero['level']}.")
    print("КОНЦОВКА 2: ПОБЕДА — свет вернулся в королевство!")
    save_game(hero)


# ---------- Игровой цикл ----------

def play(hero):
    print(f"\n🏰 {hero['name']} спускается в подземелье Тёмного лорда...")
    while hero["steps"] < DUNGEON_LENGTH:
        hero["steps"] += 1
        print(f"\n--- Шаг {hero['steps']} из {DUNGEON_LENGTH} ---")
        roll = random.randint(1, 100)
        if roll <= 45:
            alive = monster_event(hero)
        elif roll <= 70:
            artifact_event(hero)
            alive = True
        else:
            print("Пустой коридор. Только капли воды на камне...")
            alive = True
        if not alive:
            dark_ending(hero)
            return
        save_game(hero)



    print(f"\n🔥 Огромные двери открываются: {BOSS['name']} ждёт!")
    if fight(hero, BOSS):
        light_ending(hero)
    else:
        dark_ending(hero)



def new_game():
    name = input("Введите имя героя: ").strip()
    if not name:
        name = "Безымянный паладин"
    return create_hero(name)


def show_menu():
    print("\n=== ГЛАВНОЕ МЕНЮ ===")
    print("1. Новая игра")
    print("2. Продолжить")
    print("3. Выход")
    return get_choice("Ваш выбор: ", ["1", "2", "3"])


def main():
    print("ПАЛАДИН И ТЁМНЫЙ ЛОРД")
    while True:
        choice = show_menu()
        if choice == "1":
            play(new_game())
        elif choice == "2":
            hero = load_game()
            if hero:
                play(hero)
        else:
            print("👋 До встречи, паладин!")
            break


if __name__ == "__main__":
    main()
