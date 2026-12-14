# Итератор для удаления дубликатов
class Unique(object):
    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get("ignore_case", False)
        self._iter = iter(items)
        self._seen = set()

    def _normalize(self, value):
        if self.ignore_case and isinstance(value, str):
            return value.lower()
        return value

    def __next__(self):
        while True:
            item = next(self._iter)
            key = self._normalize(item)
            if key not in self._seen:
                self._seen.add(key)
                return item

    def __iter__(self):
        return self


if __name__ == "__main__":
    import sys
    from pathlib import Path

    if __package__ in (None, ""):
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

    from lab_python_fp.gen_random import gen_random

    data_int = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print("Список чисел:", list(Unique(data_int)))

    gen = gen_random(10, 1, 3)
    print("Генератор чисел:", list(Unique(gen)))

    data_str = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print("Строки (ignore_case=False):", list(Unique(data_str)))
    print("Строки (ignore_case=True):", list(Unique(data_str, ignore_case=True)))
