from mylib import *


student_DB = []

while True:
    
    option = menu()

    if option == 1:
        addrecord(student_DB)
    elif option == 2:
         showrecord(student_DB)
    elif option == 3:
         updaterecord(student_DB)  
    elif option == 4:
        deleterecord(student_DB)                
    elif option == 5:
       print("Thanks for using students management system!")
       break
    else:
        print("You enterd wrong option , try again with given options.")                    