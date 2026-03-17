from random import randint
# Access Modifier 
class Bank:
        def __init__(self):
                self.name = input("enter your name = ")
                self.__ac_no = randint(1000000,9999999)
                self.__balance = 0 
        
        def show_details(self):
                print(f'name {self.name}')
                print(f'acno {self.__ac_no}')
                print(f'balance{self.__balance}')
                
obj = Bank()
obj.show_details()