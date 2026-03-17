class Parent:
    def __init__(self):
        self._money = 10000   

class Child(Parent):
    def show(self):
        print(self._money)   
c = Child()
c.show()

print(c._money) 