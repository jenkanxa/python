#######     PUBLIC 
# class Car:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def display(self):
#         print(f"Car:{self.brand} {self.model}")

# car = Car("Toyata","Corolla")

# print(car.brand)
# print(car.model)

# car.display




########   PRIVATE
# class BankAccount:
#     def __init__(self,account_number, balance):
#         self.account_number = account_number

#         self.__balance = balance

#     def get_balance(self):
#         return self.__balance

#     def set_balance(self,amount):
#         if amount >=0:
#             self.__balance=amount
#         else:
#             print("Invalid amount! Balance cannot be negative:")   
# account=BankAccount("9821626750",2000)
# print(account.account_number)
# # print(account.get_balance())

# account.set_balance(2000)
# print(account.get_balance())
# print(account._BankAccount__balance)



# class Wallet:    
#     def __init__(self):    
#         self.balance = 500    
  
#     def _show_balance(self):  # protected method    
#         print("Balance:", self.balance)    
  
#     def __add_money(self, amount):  # private method    
#         self.balance += amount    
  
#     def add_amount(self, amount):  # public method    
#         if amount > 0:    
#             self.__add_money(amount)    
#             self._show_balance()    
#         else:    
#             print("Invalid amount!")    
      
# w = Wallet()        
# w._show_balance()      
# w.add_amount(50)    



# class Student:
#     def __init__(self):
#         self._marks =75

#     def get_marks(self):
#         return self._marks

#     def set_marks(self, value):
#         if value >=0:
#             set._marks = value
#         else:
#             print("MARKS CAN`T BE NEGATIVE!")

# s=Student()
# print(s.get_marks())
           

