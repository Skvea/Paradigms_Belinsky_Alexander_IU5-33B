import math
import sys
from typing import List, Optional


class BiquadraticEquation:
    def __init__(self, a: float = 0.0, b: float = 0.0, c: float = 0.0) -> None:
        self.a = a
        self.b = b
        self.c = c
        self.discriminant: Optional[float] = None
        self.roots: List[float] = []
        self.infinite_roots: bool = False

    @staticmethod
    def _read_coef(index: int, prompt: str) -> float:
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

    def read_coefficients(self) -> None:
        self.a = self._read_coef(1, "Введите коэффициент A: ")
        self.b = self._read_coef(2, "Введите коэффициент B: ")
        self.c = self._read_coef(3, "Введите коэффициент C: ")

    def solve(self) -> None:
        self.roots = []
        self.infinite_roots = False

        if self.a == 0.0:
            self.discriminant = None
            if self.b == 0.0:
                self.infinite_roots = (self.c == 0.0)
                return
            t = -self.c / self.b
            if t > 0.0:
                root = math.sqrt(t)
                self.roots = [-root, root]
            elif t == 0.0:
                self.roots = [0.0]
            return

        self.discriminant = self.b * self.b - 4.0 * self.a * self.c
        if self.discriminant < 0.0:
            return

        roots_set = set()
        if self.discriminant == 0.0:
            t_values = [-self.b / (2.0 * self.a)]
        else:
            sqrt_d = math.sqrt(self.discriminant)
            t_values = [
                (-self.b + sqrt_d) / (2.0 * self.a),
                (-self.b - sqrt_d) / (2.0 * self.a),
            ]

        for t in t_values:
            if t > 0.0:
                root = math.sqrt(t)
                roots_set.add(-root)
                roots_set.add(root)
            elif t == 0.0:
                roots_set.add(0.0)

        self.roots = sorted(roots_set)

    def print_result(self) -> None:
        print(f"\nУравнение: ({self.a})*x^4 + ({self.b})*x^2 + ({self.c}) = 0")
        if self.discriminant is not None:
            print(f"Дискриминант D = {self.discriminant}")
        else:
            print("Коэффициент A = 0, уравнение вырождено (решается как Bx^2 + C = 0).")

        if self.infinite_roots:
            print("Бесконечно много действительных корней (x — любое действительное число).")
        elif not self.roots:
            print("Действительных корней нет.")
        else:
            formatted_roots = ", ".join(f"{r:g}" for r in self.roots)
            print(f"Действительные корни ({len(self.roots)}): {formatted_roots}")


def main() -> None:
    print("=== Решение биквадратного уравнения (ООП-подход) ===")
    equation = BiquadraticEquation()
    equation.read_coefficients()
    equation.solve()
    equation.print_result()


if __name__ == "__main__":
    main()
