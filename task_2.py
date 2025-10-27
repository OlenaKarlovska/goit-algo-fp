''' Завдання 2. Рекурсія. Створення фрактала “дерево Піфагора” за допомогою рекурсії
Необхідно написати програму на Python, яка використовує рекурсію для створення фрактала “дерево Піфагора”.
Програма має візуалізувати фрактал “дерево Піфагора”, і користувач повинен мати можливість вказати рівень рекурсії.
'''

import turtle
import math

# --- Функція рекурсивного малювання дерева Піфагора ---
def draw_pythagoras_tree(t, branch_length, level):
    if level == 0:
        return

    # Малюємо основну гілку
    t.forward(branch_length)

    # Зберігаємо поточну позицію та кут
    x, y = t.position()
    angle = t.heading()

    # Ліва гілка
    t.left(45)
    draw_pythagoras_tree(t, branch_length * math.cos(math.radians(45)), level - 1)

    # Повертаємось у вихідне положення
    t.setheading(angle)
    t.penup()
    t.goto(x, y)
    t.pendown()

    # Права гілка
    t.right(45)
    draw_pythagoras_tree(t, branch_length * math.cos(math.radians(45)), level - 1)

    # Повертаємось назад до стовбура
    t.penup()
    t.goto(x, y)
    t.setheading(angle)
    t.pendown()
    t.backward(branch_length)

# --- Основна частина програми ---
def main():
    # Введення рівня рекурсії
    level = int(input("Введіть рівень рекурсії (наприклад, 6): "))

    # Налаштування вікна
    screen = turtle.Screen()
    screen.title("Фрактал: Дерево Піфагора")
    screen.bgcolor("white")

    # Налаштування "черепашки"
    t = turtle.Turtle()
    t.color("green")
    t.speed(0)
    t.left(90) 
    t.penup()
    t.goto(0, -200)
    t.pendown()

    # Малюємо дерево
    draw_pythagoras_tree(t, 100, level)

    # Завершення
    turtle.done()

# --- Запуск програми ---
if __name__ == "__main__":
    main()
