money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен

# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов
months = 0
current_capital = money_capital
current_spend = spend

# Расчет количества месяцев без долгов
while current_capital + salary >= current_spend:
    current_capital += salary - current_spend
    current_spend *= 1 + increase
    months += 1

print("Количество месяцев, которое можно протянуть без долгов:", months)
