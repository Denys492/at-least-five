#!/usr/bin/env python3
"""Variant 14 — Пошук мінімуму
Програма зчитує 5 чисел з консолі і виводить найменше з введених чисел.
Код захищений від некоректного введення.
Автор: Автоматично згенеровано ChatGPT
"""

def read_number(prompt: str) -> float:
    """Запитує у користувача число та повертає його як float.
    Повторює запит у випадку помилки введення.
    """
    while True:
        try:
            raw = input(prompt)
            # Дозволяємо вводити як ціле, так і дробове число
            value = float(raw.replace(',', '.'))  # дозволяємо кому або крапку
            return value
        except ValueError:
            print("Некоректне введення. Введіть, будь ласка, число (наприклад: 12 або 3.14).")

def format_number(n: float) -> str:
    """Повертає читабельний рядок: якщо число є цілим — без .0, інакше — з плаваючою комою."""
    if n.is_integer():
        return str(int(n))
    else:
        return str(n)

def main():
    print("Завдання 14 — Пошук мінімуму\nВведіть 5 чисел, і програма виведе найменше з них.")
    numbers = []
    for i in range(1, 6):
        prompt = f"Число {i}: "
        num = read_number(prompt)
        numbers.append(num)

    min_value = min(numbers)
    print(f"\nВи ввели: {', '.join(format_number(x) for x in numbers)}")
    print(f"Найменше число: {format_number(min_value)}")

if __name__ == '__main__':
    main()
