import math
import unittest
from lab_python_oop.figure import Figure
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class TestFigures(unittest.TestCase):
    def test_abstract_figure_cannot_be_instantiated(self):
        with self.assertRaises(TypeError):
            Figure() # type: ignore[abstract]

    def test_rectangle(self):
        r = Rectangle("синего", 4, 5)
        self.assertEqual(r.area(), 20)
        self.assertEqual(r.get_figure_type(), "Прямоугольник")
        self.assertEqual(r.fc.colorproperty, "синего")

    def test_circle(self):
        c = Circle("зеленого", 3)
        self.assertAlmostEqual(c.area(), math.pi * 9, places=5)
        self.assertEqual(c.get_figure_type(), "Круг")
        self.assertEqual(c.fc.colorproperty, "зеленого")

    def test_square(self):
        s = Square("красного", 5)
        self.assertEqual(s.area(), 25)
        self.assertEqual(s.get_figure_type(), "Квадрат")
        self.assertEqual(s.fc.colorproperty, "красного")


if __name__ == "__main__":
    unittest.main()
