from operator import itemgetter


class Teacher:
    """Преподаватель."""

    def __init__(self, teacher_id: int, fio: str, hours: int, course_id: int):
        self.id = teacher_id
        self.fio = fio
        self.hours = hours  # учебная нагрузка в часах (количественный признак)
        self.course_id = course_id


class Course:
    """Учебный курс."""

    def __init__(self, course_id: int, name: str):
        self.id = course_id
        self.name = name


class TeacherCourse:
    """Связь многие-ко-многим между преподавателями и учебными курсами."""

    def __init__(self, course_id: int, teacher_id: int):
        self.course_id = course_id
        self.teacher_id = teacher_id


def get_sample_data():
    """Возвращает тестовые наборы курсов, преподавателей и связей."""
    courses = [
        Course(1, "Базы данных"),
        Course(2, "Математический анализ"),
        Course(3, "Программирование на Python"),
        Course(11, "Базы данных (углублённый)"),
        Course(22, "Математический анализ (доп.)"),
        Course(33, "Программирование на Python (практикум)"),
    ]

    teachers = [
        Teacher(1, "Смирнов", 120, 1),
        Teacher(2, "Кузнецова", 90, 2),
        Teacher(3, "Гапанюк", 150, 3),
        Teacher(4, "Попов", 100, 3),
        Teacher(5, "Волкова", 80, 3),
    ]

    teachers_courses = [
        TeacherCourse(1, 1),
        TeacherCourse(2, 2),
        TeacherCourse(3, 3),
        TeacherCourse(3, 4),
        TeacherCourse(3, 5),
        TeacherCourse(11, 1),
        TeacherCourse(22, 2),
        TeacherCourse(33, 3),
        TeacherCourse(33, 4),
        TeacherCourse(33, 5),
    ]

    return courses, teachers, teachers_courses


def build_one_to_many(courses, teachers):
    """Соединяет данные по связи один-ко-многим."""
    return [
        (t.fio, t.hours, c.name)
        for c in courses
        for t in teachers
        if t.course_id == c.id
    ]


def build_many_to_many(courses, teachers, teachers_courses):
    """Соединяет данные по связи многие-ко-многим."""
    many_to_many_temp = [
        (c.name, tc.course_id, tc.teacher_id)
        for c in courses
        for tc in teachers_courses
        if c.id == tc.course_id
    ]
    return [
        (t.fio, t.hours, course_name)
        for course_name, _course_id, teacher_id in many_to_many_temp
        for t in teachers
        if t.id == teacher_id
    ]


def task_b1(one_to_many):
    """Запрос Б1: список связанных преподавателей и курсов, отсортированный по фамилии."""
    return sorted(one_to_many, key=itemgetter(0))


def task_b2(courses, one_to_many):
    """Запрос Б2: курсы и количество преподавателей в них (по убыванию количества)."""
    unsorted = []
    for c in courses:
        c_teachers = list(filter(lambda i: i[2] == c.name, one_to_many))
        if len(c_teachers) > 0:
            unsorted.append((c.name, len(c_teachers)))
    return sorted(unsorted, key=itemgetter(1), reverse=True)


def task_b3(many_to_many, suffix="ов"):
    """Запрос Б3: преподаватели с фамилией на заданный суффикс и их курсы."""
    res = {}
    for fio, _, course_name in many_to_many:
        if fio.endswith(suffix):
            res.setdefault(fio, []).append(course_name)
    return res


def main():
    courses, teachers, teachers_courses = get_sample_data()
    one_to_many = build_one_to_many(courses, teachers)
    many_to_many = build_many_to_many(courses, teachers, teachers_courses)

    print("Задание Б1")
    print(task_b1(one_to_many))

    print("\nЗадание Б2")
    print(task_b2(courses, one_to_many))

    print("\nЗадание Б3")
    print(task_b3(many_to_many))


if __name__ == "__main__":
    main()
