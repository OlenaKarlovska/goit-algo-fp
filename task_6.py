''' Завдання 6. Жадібні алгоритми та динамічне програмування
Необхідно написати програму на Python, яка використовує два підходи:
жадібний алгоритм та алгоритм динамічного програмування для розв’язання задачі вибору їжі з найбільшою сумарною калорійністю в межах обмеженого бюджету.
Кожен вид їжі має вказану вартість і калорійність. Дані про їжу представлені у вигляді словника, де ключ — назва страви,
 а значення — це словник з вартістю та калорійністю.
items = {
  "pizza": {"cost": 50, "calories": 300},
  "hamburger": {"cost": 40, "calories": 250},
  "hot-dog": {"cost": 30, "calories": 200},
  "pepsi": {"cost": 10, "calories": 100},
  "cola": {"cost": 15, "calories": 220},
  "potato": {"cost": 25, "calories": 350}
}
Розробіть функцію greedy_algorithm жадібного алгоритму, яка вибирає страви, максимізуючи співвідношення калорій до вартості, не перевищуючи заданий бюджет.
Для реалізації алгоритму динамічного програмування створіть функцію dynamic_programming,
 яка обчислює оптимальний набір страв для максимізації калорійності при заданому бюджеті.
'''

#   Дані про їжу
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

#  Жадібний алгоритм
def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )
    total_cost = 0
    total_calories = 0
    chosen = []
    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            chosen.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return {
        "chosen": chosen,
        "total_cost": total_cost,
        "total_calories": total_calories
    }

#   Алгоритм динамічного програмування
def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)
    DP = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    # Заповнюємо таблицю
    for i in range(1, n + 1):
        cost = items[names[i - 1]]["cost"]
        calories = items[names[i - 1]]["calories"]
        for w in range(1, budget + 1):
            if cost <= w:
                DP[i][w] = max(DP[i - 1][w], DP[i - 1][w - cost] + calories)
            else:
                DP[i][w] = DP[i - 1][w]
    # Відновлюємо набір страв
    res_calories = DP[n][budget]
    w = budget
    chosen = []

    for i in range(n, 0, -1):
        if res_calories <= 0:
            break
        if res_calories == DP[i - 1][w]:
            continue
        else:
            name = names[i - 1]
            chosen.append(name)
            res_calories -= items[name]["calories"]
            w -= items[name]["cost"]

    chosen.reverse()

    total_cost = sum(items[i]["cost"] for i in chosen)
    total_calories = sum(items[i]["calories"] for i in chosen)

    return {
        "chosen": chosen,
        "total_cost": total_cost,
        "total_calories": total_calories
    }

#   Демонстрація роботи
if __name__ == "__main__":
    budget = int(input("Введіть бюджет: "))

    print("\n--- Жадібний алгоритм ---")
    greedy_result = greedy_algorithm(items, budget)
    print("Обрані страви:", greedy_result["chosen"])
    print("Загальна вартість:", greedy_result["total_cost"])
    print("Сумарна калорійність:", greedy_result["total_calories"])

    print("\n--- Динамічне програмування ---")
    dp_result = dynamic_programming(items, budget)
    print("Оптимальний набір:", dp_result["chosen"])
    print("Загальна вартість:", dp_result["total_cost"])
    print("Сумарна калорійність:", dp_result["total_calories"])
