import unittest

from rk2 import (
    build_many_to_many,
    build_one_to_many,
    get_sample_data,
    task_b1,
    task_b2,
    task_b3,
)


class TestRK2Queries(unittest.TestCase):
    def setUp(self):
        self.courses, self.teachers, self.teachers_courses = get_sample_data()
        self.one_to_many = build_one_to_many(self.courses, self.teachers)
        self.many_to_many = build_many_to_many(
            self.courses, self.teachers, self.teachers_courses
        )

    def test_task_b1_sorted_by_teacher_fio(self):
        expected = [
            ("Волкова", 80, "Программирование на Python"),
            ("Гапанюк", 150, "Программирование на Python"),
            ("Кузнецова", 90, "Математический анализ"),
            ("Попов", 100, "Программирование на Python"),
            ("Смирнов", 120, "Базы данных"),
        ]
        self.assertEqual(task_b1(self.one_to_many), expected)

    def test_task_b2_course_teacher_counts(self):
        expected = [
            ("Программирование на Python", 3),
            ("Базы данных", 1),
            ("Математический анализ", 1),
        ]
        self.assertEqual(task_b2(self.courses, self.one_to_many), expected)

    def test_task_b3_teachers_ending_with_ov(self):
        expected = {
            "Смирнов": ["Базы данных", "Базы данных (углублённый)"],
            "Попов": [
                "Программирование на Python",
                "Программирование на Python (практикум)",
            ],
        }
        self.assertEqual(task_b3(self.many_to_many), expected)


if __name__ == "__main__":
    unittest.main()
