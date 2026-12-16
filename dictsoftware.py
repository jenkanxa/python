import os



student_DB = {}

while True:
    input("press enter for continue")
    os.system('cls')
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    option = input("Enter your choice: ")

    if option == "1":
        roll_no = input("Enter Roll Number")
        if roll_no in student_DB:
            print("!!! Student already exists!!!")
        else:
            name = input("Enter  name")
            age = input("Enter age")
            student_DB[roll_no] = {
                "name": name, "age": age
            }
            print("Student added succesfully")    


    elif option == "2":
        if student_DB == {}:
            print("No Student Records Found")
        else:
            for x, y in student_DB.items():
                print("---SHOWING STUDENT DETAILS---")
                print("Roll Number:", x)
                print("Name:", y["name"])
                print("Age:", y["age"])
                print("------------")


    elif option == "3":
        roll_no = input("Enter Roll Number: ")

        if roll_no in student_DB:
            student_DB[roll_no]["name"] = input("Enter New Name: ")
            student_DB[roll_no]["age"] = input("Enter New Age: ")

            print("--Student Updated Successfully--")
        else:
            print("Student Not Found")


    elif option == "4":
        roll_no = input("Enter Roll Number: ")

        if roll_no in student_DB:
            student_DB.pop(roll_no)
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")


    elif option == "5":
        print("-------Thank You-------")
        break
    else:
        print("Invalid option")