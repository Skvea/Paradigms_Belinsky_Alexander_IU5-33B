class FigureColor:
    """Класс «Цвет фигуры»."""

    def __init__(self):
        self._color = None

    @property
    def colorproperty(self):
        """Getter для свойства цвета."""
        return self._color

    @colorproperty.setter
    def colorproperty(self, value):
        """Setter для свойства цвета."""
        self._color = value
