import matplotlib.pyplot as plt
import matplotlib.patches as patches

class Rectangle:
    def __init__(self, border_color, border_thickness, fill_color, width):
        self.border_color = border_color  
        self.border_thickness = border_thickness  
        self.fill_color = fill_color  
        self.width = width  

    def display(self):
        fig, ax = plt.subplots(figsize=(8, 8))
        rect = patches.Rectangle((0, 0), self.width, self.width, 
                                linewidth=self.border_thickness, 
                                edgecolor=self.border_color, 
                                facecolor=self.fill_color,
                                alpha=0.7)
        ax.add_patch(rect)
        ax.set_aspect('equal')
        ax.set_xlim(0, self.width + 2)
        ax.set_ylim(0, self.width + 2)
        ax.set_title('Rectangle Visualization')
        ax.grid(True, alpha=0.3)
        plt.show()

    def show_properties(self):
        print("Rectangle Properties:")
        print(f"Border color: {self.border_color}")
        print(f"Border thickness: {self.border_thickness}")
        print(f"Fill color: {self.fill_color}")
        print(f"Width: {self.width}")
        print(f"Area: {self.width * self.width}")
        print(f"Perimeter: {4 * self.width}")


class Trapezoid(Rectangle):
    def __init__(self, border_color, border_thickness, fill_color, base1, height, base2, side):
        super().__init__(border_color, border_thickness, fill_color, base1)
        self.height = height
        self.base2 = base2
        self.side = side

    def display(self):
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Вершины трапеции (предполагаем, что это равнобедренная трапеция)
        vertices = [
            (0, 0),
            (self.width, 0),
            (self.width - (self.width - self.base2)/2, self.height),
            ((self.width - self.base2)/2, self.height)
        ]
        
        trapezoid = patches.Polygon(vertices, 
                                   closed=True, 
                                   linewidth=self.border_thickness, 
                                   edgecolor=self.border_color, 
                                   facecolor=self.fill_color,
                                   alpha=0.7)
        
        ax.add_patch(trapezoid)
        ax.set_aspect('equal')
        ax.set_xlim(-1, max(self.width, self.base2) + 2)
        ax.set_ylim(-1, self.height + 2)
        ax.set_title('Trapezoid Visualization')
        ax.grid(True, alpha=0.3)
        plt.show()

    def show_properties(self):
        print("Trapezoid Properties:")
        print(f"Border color: {self.border_color}")
        print(f"Border thickness: {self.border_thickness}")
        print(f"Fill color: {self.fill_color}")
        print(f"Base 1: {self.width}")
        print(f"Height: {self.height}")
        print(f"Base 2: {self.base2}")
        print(f"Side length: {self.side}")
        
        # Пример расчета площади трапеции
        area = 0.5 * (self.width + self.base2) * self.height
        print(f"Approximate area: {area:.2f}")