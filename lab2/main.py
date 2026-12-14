from colorama import Fore, Style, init
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    init(autoreset=True)  # Метод внешнего пакета colorama
    n = 3  # Номер варианта

    r = Rectangle("синего", n, n)
    c = Circle("зеленого", n)
    s = Square("красного", n)

    print(Fore.BLUE + repr(r))
    print(Fore.GREEN + repr(c))
    print(Fore.RED + repr(s))
    print(Style.RESET_ALL + "Вывод завершен.")


if __name__ == "__main__":
    main()
