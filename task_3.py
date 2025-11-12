class Rectangle:
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)


width = float(input("Введите ширину прямоугольника: "))
height = float(input("Введите высоту прямоугольника: "))

rect = Rectangle(width, height)

print(f"\nРезультаты для прямоугольника {width} x {height}:")
print(f"Площадь: {rect.area():.2f}")
print(f"Периметр: {rect.perimeter():.2f}")