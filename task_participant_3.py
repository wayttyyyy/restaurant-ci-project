def process_participant_3_data(data_list):
    """
    Функція Третього Учасника: фільтрує список,
    залишаючи лише унікальні значення та сортує їх.
    """
    if not data_list:
        return []
    
    unique_data = list(set(data_list))
    return sorted(unique_data)

# Невеликий тест для самоперевірки
if __name__ == "__main__":
    sample_data = [5, 2, 9, 2, 5, 1]
    print("Вхідні дані:", sample_data)
    print("Результат Учасника 3:", process_participant_3_data(sample_data))