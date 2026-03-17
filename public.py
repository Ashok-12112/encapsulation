class Car:
    def __init__(self):
        self.brand = "Toyota"   

    def show(self):
        print(self.brand)

c = Car()
print(c.brand)   
c.show()