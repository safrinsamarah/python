class Product:

    def __init__(self,name,price,stock=0,tags=None):
        self.name = name
        self.price = max(price,0)
        self.stock = max(stock,0)
        if tags is None:
            tags = []
        self.tags = tags

    def total_value(self):
        return self.price * self.stock
    
    def sell(self, quantity):
        if quantity > self.stock:
            print(f"only {self.stock} {self.name} is left!")
        else:
            self.stock -= quantity
            print(f"sold {quantity} {self.name}")

    def __str__(self):
        return f"{self.name}: ${self.price} x {self.stock} = ${self.total_value()} {self.tags}"

notebook = Product("notebook",50,10)
pen = Product("pen",4)
broken = Product("Mystery Box",-20,-3)

notebook.tags.append("school")
notebook.sell(4)
pen.sell(1)

print(notebook)
print(pen)
print(broken)

