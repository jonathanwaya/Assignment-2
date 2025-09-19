class Shape:
    def __init__(self):
        print("Shape initialized")

    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__()  # Call Shape's constructor
        self.width = width
        self.height = height

    def calculate_area(self):
        super().calculate_area()  # Optional call to base method
        return self.width * self.height

# Example usage
rect = Rectangle(2, 6)
print("Area:", rect.calculate_area())