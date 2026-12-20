class Rectangle:

    #Construtor -> object's attributes
    def __init__(self,length,width):
        self.length = length
        self.width = width
    
    #Method for calculating area
    def area(self):
        return self.length * self.width

    #method for calculating perimeter 
    def perimeter(self):
        return 2*(self.length+self.width)
    
rect = Rectangle(6, 4)
print("area: ", rect.area())
print("Perimeter: ", rect.perimeter())

