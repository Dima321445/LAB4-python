def validate_time(hours, minutes):
    # Перевірка коректності введеного часу
    if not (1 <= hours <= 12):
        return False
    if not (0 <= minutes < 60):
        return False
    return True

def convert_to_24h(hours, half):
    # Перетворення у формат 24 години
    if half == "a":  # AM
        return 0 if hours == 12 else hours
    elif half == "p":  # PM
        return 12 if hours == 12 else hours + 12
    else:
        return None

def time_to_midnight(hours24, minutes):
    # Обчислення часу до опівночі
    total_minutes = hours24 * 60 + minutes
    remaining = 24 * 60 - total_minutes
    return remaining // 60, remaining % 60
