# class Employee:    
#     def __init__(self, name, id):    
#         self.id = id    
#         self.name = name    
  
#     def display(self):    
#         print("ID:", self.id)    
#         print("Name:", self.name)    
     
# emp1 = Employee("John", 101)    
# emp2 = Employee("David", 102)    
  
# emp1.display()    
# emp2.display()
# print()    

# class Student:    
#     count = 0    
  
#     def __init__(self):    
#         Student.count = Student.count + 1    
      
# s1 = Student()    
# s2 = Student()    
# s3 = Student() 
# s4 = Student()   
  
# print("The number of students:", Student.count)    


# class Student:    
#     def __init__(self):    
#         print("This is non-parameterized constructor")    
  
#     def show(self, name):    
#         print("Hello", name)    
  
# student = Student()    
# student.show("John")    


# class Student:  
#     roll_num = 101  
#     name = "Joseph"  
  
#     def display(self):  
#         print(self.roll_num,self.name)  
  
# st = Student()  
# st.display()  

# class Student:  
#     def __init__(self):  
#         print("The First Constructor")  
#     # def __init__(self):  
#     #     print("The second contructor")  
  
# st = Student()  

# class Animal:    
#     def speak(self):    
#         print("Animal Speaking")    
    
# class Dog(Animal):    
#     def bark(self):    
#         print("Dog barking")    
  
# d = Dog()    
# # d.bark()    
# # d.speak()  


# class Calculation1:    
#     def summation(self, a, b):    
#         return a + b    
  
# class Calculation2:    
#     def multiplication(self, a, b):    
#         return a * b    
  
# class Derived(Calculation1, Calculation2):    
#     def divide(self, a, b):    
#         return a / b    
  
# d = Derived()    
# print(d.summation(10, 20))    
# print(d.multiplication(10, 20))    
# print(d.divide(100, 220))  


# class Person:    
#     def __init__(self, name):    
#         self.name = name    
  
# class Student(Person):    
#     def __init__(self, name, age):    
#         super().__init__(name)    
#         self.age = age    
  
#     def show(self):    
#         print("Name:", self.name)    
#         print("Age:", self.age)    
  
# s = Student("mohit", 17)    
# s.show()  
