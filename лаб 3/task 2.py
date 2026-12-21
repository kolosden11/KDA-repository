# TODO Напишите функцию find_common_participants

def find_common_participants(participants_first, participants_second, delimiter=','):
    group1 = participants_first.split(delimiter)
    group2 = participants_second.split(delimiter)

    common = set(group1) & set(group2)

    return sorted(common)


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# Проверка с разделителем по умолчанию