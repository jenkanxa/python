def menu():
    input("press enter for continue")
    import os
    os.system('cls')
    print("="*10,"Menu","="*10)
    print("1. Add student ")
    print("2. Show Student ")
    print("3. Upadate Student ")
    print("4. Delete Student ")
    print("5. Exit ")
    
    option = int(input("enter your choice"))


def addrecord(student_DB):
    rollno = int(input("enter studnet rollno : "))
    name = input("enter  student name : ")
    age = int(input("enter student age : "))
    student_DB.append([rollno,name,age])
    print("Student details have been added successfully")


def showrecord(student_DB):
             print("Displaying all student records")
             print(student_DB)
   

def updaterecord(student_DB):
            rn = int(input("enter rollno for update-details"))
            found = False

            for s in student_DB:
              if(s[0]==rn):
                s[1] = input("enter name for update: ")
                s[2] = int(input("enter age for update: "))
                print("Student details have been updated! ")
                found = True
                break
            if found == False:
             print("Student not found!! ")  

def deleterecord(student_DB):
    rn = int(input("enter rollno for delete "))
    found = False
    for s in student_DB:
                if(s[0]==rn):
                    student_DB.remove(s)
                    print("Student record has been deleted successfully!")
                    found = True
                    break
                if not found:
                 print("Student not found!!") 

                   