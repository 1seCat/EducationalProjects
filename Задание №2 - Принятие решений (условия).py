def sleepCount():
    h=int(input("Сколько вы спали(в часах): "))
    if h<5:
        print("Недосып. Совет: попробуйте лечь пораньше.")
    elif h>=5 and h<=8:
        print("Нормальный сон.")
    elif h>8:
        print("Много сна. Возможно, вы перегружены.")
    else:
        print("Некорректное значение")
    return h


def eatCount():
    c = int(input("Сколько приемов пищи было за день?: "))
    if c==0:
        print("Вы не ели сегодня! Срочно поешьте.")
    elif c >= 1 and c <= 2:
        print("Маловато. Старайтесь есть 3 раза в день.")
    elif c >= 3:
        print("Отлично! Вы соблюдаете режим.")
    else:
        print("Некорректное значение")
    return c


def jobCount():
    h = int(input("Сколько сегодня вы учились/работали?(в часах): "))
    if h < 2:
        print("День прошёл легко. Может, стоит сделать что-то полезное?")
    elif h >= 2 and h <= 6:
        print("Нормальная нагрузка.")
    elif h > 6:
        print("Много работы. Не забудьте отдохнуть.")
    else:
        print("Некорректное значение")

def fizCount():
    YN= input("Занимались ли вы физической активностью? (да/нет): ")
    if YN == "да":
        print("Молодец! Спорт — это здоровье.")
    elif YN =="нет":
        print("Попробуйте размяться хотя бы 10 минут.")
    else:
        print("Некорректное значение")


def moodCount():
    h = int(input("Общее настроение от 1 до 10: "))
    if h < 4:
        print("Похоже, день был тяжёлым. Постарайтесь отдохнуть.")
    if h > 3 and h <8:
        print("Неплохо. Завтра может быть лучше!")
    if h > 7 and h < 11:
        print("Отлично! Рад за вас!")
    else:
        print("Некорректное значение")
    return h

def conclusionD(mood, sleep, eat):
    if mood>= 8 and sleep >= 6 and eat>=3:
        print("Поздравляем! Вы хорошо заботились о себе сегодня.")
    else: print("Есть над чем поработать. Маленькие шаги каждый день — путь к балансу!")


sleep=sleepCount()
eat=eatCount()
jobCount()
fizCount()
mood=moodCount()
conclusionD(mood, sleep, eat)
