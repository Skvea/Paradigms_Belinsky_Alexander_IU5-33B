import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lab_python_fp.cm_timer import cm_timer_1
from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.print_result import print_result
from lab_python_fp.unique import Unique

default_path = Path(__file__).resolve().parent / "data_light.json"
path = sys.argv[1] if len(sys.argv) > 1 else str(default_path)

with open(path, encoding="utf-8") as f:
    data = json.load(f)


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.lower)


@print_result
def f2(arg):
    return list(filter(lambda s: s.lower().startswith("программист"), arg))


@print_result
def f3(arg):
    return list(map(lambda s: f"{s} с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [
        f"{role}, зарплата {salary} руб."
        for role, salary in zip(arg, salaries)
    ]


if __name__ == "__main__":
    with cm_timer_1():
        f4(f3(f2(f1(data))))
