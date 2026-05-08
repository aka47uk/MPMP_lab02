import statistics

# Повертає середнє значення
def get_average(data_dict):
    values = list(data_dict.values())
    if values:
        return sum(values) / len(values)
    else:
        return 0

# Повертає мінімальне значення
def get_min(data_dict):
    values = list(data_dict.values())
    if values:
        return min(values)
    else:
        return 0

# Повертає максимальне значення
def get_max(data_dict):
    values = list(data_dict.values())
    if values:
        return max(values)
    else:
        return 0

# Повертає медіану
def get_median(data_dict):
    values = list(data_dict.values())
    if values:
        return statistics.median(values)
    else:
        return 0

# Пошук різких змін
def find_jumps(data_dict, threshold):
    jumps = []
    keys = list(data_dict.keys())
    for i in range(len(keys) - 1):
        k1, k2 = keys[i], keys[i+1]
        diff = abs(data_dict[k1] - data_dict[k2])
        if diff > threshold:
            jumps.append(f"{k1} → {k2} ({round(diff, 2)})")
    return jumps

# Вивід таблиці значень
def show_table(data_dict, title):
    print(f"\n=== Таблиця показів: {title} ===")
    print(f"{'Мітка часу':<10} | {'Значення':<10}")
    for label, value in data_dict.items():
        print(f"{label:<11} {value:<10}")