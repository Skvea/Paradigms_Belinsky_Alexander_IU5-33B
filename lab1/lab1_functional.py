import math
import sys
from typing import Optional, Tuple


def try_parse_float(value: str) -> Optional[float]:
    try:
        num = float(value)
        return num if math.isfinite(num) else None
    except ValueError:
        return None


def read_coef_interactive(prompt: str) -> float:
    match try_parse_float(input(prompt)):
        case None:
            print("Ошибка: введите корректное действительное число.")
            return read_coef_interactive(prompt)
        case val:
            return val


def get_coef(index: int, prompt: str, argv: Tuple[str, ...]) -> float:
    match argv[index] if len(argv) > index else None:
        case None:
            return read_coef_interactive(prompt)
        case raw_str:
            match try_parse_float(raw_str):
                case None:
                    print("Ошибка: введите корректное действительное число.")
                    return read_coef_interactive(prompt)
                case val:
                    return val


def roots_from_t(t: float) -> Tuple[float, ...]:
    match t:
        case val if val > 0.0:
            root = math.sqrt(val)
            return (-root, root)
        case 0.0:
            return (0.0,)
        case _:
            return ()


def solve_biquadratic(a: float, b: float, c: float) -> Tuple[Optional[float], Tuple[float, ...], bool]:
    match (a, b, c):
        case (0.0, 0.0, 0.0):
            return (None, (), True)
        case (0.0, 0.0, _):
            return (None, (), False)
        case (0.0, _, _):
            return (None, roots_from_t(-c / b), False)
        case _:
            discriminant = b * b - 4.0 * a * c
            match discriminant:
                case d if d < 0.0:
                    return (d, (), False)
                case 0.0:
                    t = -b / (2.0 * a)
                    return (0.0, roots_from_t(t), False)
                case d:
                    sqrt_d = math.sqrt(d)
                    t_values = ((-b + sqrt_d) / (2.0 * a), (-b - sqrt_d) / (2.0 * a))
                    all_roots = tuple(sorted(set(r for t in t_values for r in roots_from_t(t))))
                    return (d, all_roots, False)


def format_result(
    a: float,
    b: float,
    c: float,
    solution: Tuple[Optional[float], Tuple[float, ...], bool],
) -> str:
    discriminant, roots, infinite_roots = solution
    header = f"\nУравнение: ({a})*x^4 + ({b})*x^2 + ({c}) = 0\n"

    match discriminant:
        case None:
            disc_line = "Коэффициент A = 0, уравнение вырождено (решается как Bx^2 + C = 0).\n"
        case d:
            disc_line = f"Дискриминант D = {d}\n"

    match (infinite_roots, roots):
        case (True, _):
            roots_line = "Бесконечно много действительных корней (x — любое действительное число)."
        case (False, ()):
            roots_line = "Действительных корней нет."
        case (False, non_empty_roots):
            formatted = ", ".join(f"{r:g}" for r in non_empty_roots)
            roots_line = f"Действительные корни ({len(non_empty_roots)}): {formatted}"

    return header + disc_line + roots_line


def main() -> None:
    print("=== Решение биквадратного уравнения (функциональный подход) ===")
    argv = tuple(sys.argv)
    a = get_coef(1, "Введите коэффициент A: ", argv)
    b = get_coef(2, "Введите коэффициент B: ", argv)
    c = get_coef(3, "Введите коэффициент C: ", argv)

    solution = solve_biquadratic(a, b, c)
    print(format_result(a, b, c, solution))


if __name__ == "__main__":
    main()
