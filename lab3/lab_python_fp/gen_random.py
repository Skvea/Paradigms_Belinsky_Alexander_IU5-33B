import random

# Пример:
# gen_random(5, 1, 3) должен выдать выдать 5 случайных чисел
# в диапазоне от 1 до 3, например 2, 2, 3, 2, 1
# Hint: типовая реализация занимает 2 строки


def gen_random(num_count, begin, end):
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == "__main__":
    print("5 чисел в [1, 3]:", list(gen_random(5, 1, 3)))
    print("7 чисел в [-5, 5]:", list(gen_random(7, -5, 5)))
