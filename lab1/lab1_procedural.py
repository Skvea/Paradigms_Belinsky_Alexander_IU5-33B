import math
import sys


def get_coef(index: int, prompt: str) -> float:
    if len(sys.argv) > index:
        coef_str = sys.argv[index]
        try:
            coef = float(coef_str)
            if math.isfinite(coef):
                return coef
        except ValueError:
            pass
        print(f"Некорректное значение параметра командной строки: {coef_str!r}. Введите заново.")

    while True:
        coef_str = input(prompt)
        try:
            coef = float(coef_str)
            if math.isfinite(coef):
                return coef
        except ValueError:
            pass
        print("Ошибка: введите корректное действительное число.")


def solve_biquadratic(a: float, b: float, c: float):

    if a == 0.0:
        if b == 0.0:
            return None, [], (c == 0.0)
        t = -c / b
        if t < 0.0:
            return None, [], False
        if t == 0.0:
            return None, [0.0], False
        root = math.sqrt(t)
        return None, [-root, root], False

    discriminant = b * b - 4.0 * a * c
    if discriminant < 0.0:
        return discriminant, [], False

    roots_set = set()
    if discriminant == 0.0:
        t_values = [-b / (2.0 * a)]
    else:
        sqrt_d = math.sqrt(discriminant)
        t_values = [(-b + sqrt_d) / (2.0 * a), (-b - sqrt_d) / (2.0 * a)]

    for t in t_values:
        if t > 0.0:
            root = math.sqrt(t)
            roots_set.add(-root)
            roots_set.add(root)
        elif t == 0.0:
            roots_set.add(0.0)

    return discriminant, sorted(roots_set), False


def print_result(a: float, b: float, c: float, discriminant, roots: list, infinite_roots: bool) -> None:
    print(f"\nУравнение: ({a})*x^4 + ({b})*x^2 + ({c}) = 0")
    if discriminant is not None:
        print(f"Дискриминант D = {discriminant}")
    else:
        print("Коэффициент A = 0, уравнение вырождено (решается как Bx^2 + C = 0).")

    if infinite_roots:
        print("Бесконечно много действительных корней (x — любое действительное число).")
    elif not roots:
        print("Действительных корней нет.")
    else:
        formatted_roots = ", ".join(f"{r:g}" for r in roots)
        print(f"Действительные корни ({len(roots)}): {formatted_roots}")


def main() -> None:
    print("=== Решение биквадратного уравнения (процедурный подход) ===")
    a = get_coef(1, "Введите коэффициент A: ")
    b = get_coef(2, "Введите коэффициент B: ")
    c = get_coef(3, "Введите коэффициент C: ")

    discriminant, roots, infinite_roots = solve_biquadratic(a, b, c)
    print_result(a, b, c, discriminant, roots, infinite_roots)


if __name__ == "__main__":
    main()
