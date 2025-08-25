from geometry_shapes import Rectangle
from geometry_shapes import Trapezoid

# Создаем квадрат с заданными параметрами
square_shape = Rectangle("yellow", 2, "black", 5)
square_shape.display()
square_shape.show_properties()

# Создаем четырехугольник с произвольными сторонами
custom_quadrilateral = Trapezoid("green", 3, "yellow", 10, 6, 13, 8)
custom_quadrilateral.display()
custom_quadrilateral.show_properties()
