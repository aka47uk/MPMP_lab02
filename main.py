import sensors

# Перетворювання рядків на дійсні числа
def parse_input(input_str):
    splited_temp = input_str.split()
    if not splited_temp:
        print("Рядок порожній")
        exit()

    numbers = []
    for numbr in splited_temp:
        clean_numbr = numbr.replace('.', '', 1).replace('-', '', 1)
        
        if clean_numbr.isdigit():
            numbers.append(float(numbr))
        else:
            print(f"'{numbr}' не є коректним числом.")
            exit()
            
    return numbers

# Створення словника
def create_data_dict(turb_list, sal_list, chlor_list):
    data = {"Мутність": {}, "Солоність": {}, "Хлор": {}}
    for i in range(len(turb_list)):
        label = f"T{i+1}"
        data["Мутність"][label] = turb_list[i]
        data["Солоність"][label] = sal_list[i]
        data["Хлор"][label] = chlor_list[i]
    return data

# Вивід таблиці та статистики
def process_measurements(title, data_dict, threshold, unit):
    sensors.show_table(data_dict, title)
    
    average_val = sensors.get_average(data_dict)
    min_val = sensors.get_min(data_dict)
    max_val = sensors.get_max(data_dict)
    med_val = sensors.get_median(data_dict)
    harshly_changes = sensors.find_jumps(data_dict, threshold)
    print(f"\nСереднє значення: {round(average_val, 2)} {unit}")
    print(f"Мінімум: {min_val} {unit}")
    print(f"Максимум: {max_val} {unit}")
    print(f"Медіана: {med_val} {unit}")
    
    if harshly_changes:
        print(f"Різкі перепади (> {threshold} {unit}): {', '.join(harshly_changes)}")
    else:
        print(f"Різких перепадів (> {threshold} {unit}) не виявлено.")

def main():
    print("=== Система контролю басейну ===")
    
    # Введення даних
    input_turb = input("Введіть Мутність (NTU): ")
    input_sal = input("Введіть Солоність (ppm): ")
    input_chlor = input("Введіть Хлор (мг/л): ")

    # Перетворювання рядків на дійсні числа
    turb_list = parse_input(input_turb)
    sal_list = parse_input(input_sal)
    chlor_list = parse_input(input_chlor)

    if not (turb_list and sal_list and chlor_list):
        print("Помилка введення даних. Завершення програми.")
        exit()

    if not (len(turb_list) == len(sal_list) == len(chlor_list)):
        print("Кількість значень у рядках має бути однаковою.")
        exit()

    # Створення словника
    data = create_data_dict(turb_list, sal_list, chlor_list)

    # Вивід таблиці та статистики
    process_measurements("Мутність", data["Мутність"], 5, "NTU")
    process_measurements("Солоність", data["Солоність"], 100, "ppm")
    process_measurements("Хлор", data["Хлор"], 0.5, "мг/л")

if __name__ == "__main__":
    main()