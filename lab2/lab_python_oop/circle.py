import math
from lab_python_oop.figure import Figure
from lab_python_oop.color import FigureColor


class Circle(Figure):
    """Класс «Круг»."""

    FIGURE_TYPE = "Круг"

    @classmethod
    def get_figure_type(cls):
        return cls.FIGURE_TYPE

    def __init__(self, color_param, radius_param):
        self.radius = radius_param
        self.fc = FigureColor()
        self.fc.colorproperty = color_param

    def area(self):
        return math.pi * (self.radius ** 2)

    def __repr__(self):
        return "{} {} цвета радиусом {} площадью {:.4f}.".format( # noqa: UP032
            Circle.get_figure_type(),
            self.fc.colorproperty,
            self.radius,
            self.area(),
        )
