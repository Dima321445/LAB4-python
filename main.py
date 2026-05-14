from module import validate_time, convert_to_24h, time_to_midnight

try:
    # Спроба прочитати дані з файлу MyData
    with open("MyData", "r", encoding="utf-8") as f:
        data = f.read().split()
        lang = data[0]
        hours = int(data[1])
        minutes = int(data[2])
        half = data[3]
        print("Дані успішно прочитані з файлу MyData")
except:
    # Якщо файл відсутній або некоректний → вводимо вручну
    hours = int(input("Введіть час (ч): "))
    minutes = int(input("Введіть час (м): "))
    half = input("Введіть половину доби (a/p): ").strip().lower()
    lang = input("Введіть мову інтерфейсу (uk/en): ").strip().lower()
    with open("MyData", "w", encoding="utf-8") as f:
        f.write(f"{lang} {hours} {minutes} {half}")
    print("Дані збережено в файл MyData")

# Перевірка коректності
if not validate_time(hours, minutes):
    print("Некоректний час!")
else:
    hours24 = convert_to_24h(hours, half)
    if hours24 is None:
        print("Некоректна половина доби!")
    else:
        h_left, m_left = time_to_midnight(hours24, minutes)
        if lang == "uk":
            print(f"Мова: Українська")
            print(f"Час (ч м): {hours} {minutes}")
            print(f"Половина доби: {half}")
            print(f"До опівночі залишилося {h_left} годин {m_left} хвилин")
        else:
            print(f"Language: English")
            print(f"Time (h m): {hours} {minutes}")
            print(f"Half of day: {half}")
            print(f"Time left until midnight: {h_left} hours {m_left} minutes")
