import json
import os

def fetch():
    file = open("db1.bat", "r+")
    data = json.load(file)
    file.close()

    if data:
        return data
    else:
        return []


def store(record):
    data = fetch()
    file = open("db1.bat", "w")
    data.append(record)
    json.dump(data, file)
    file.close()


while True:
    input("Press enter for continue")
    os.system("cls")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    option = input("Enter your choice: ")

    if option == "1":
        roll_no = input("Enter Roll Number: ")
        data = fetch()
        found = False
        for x in data:
            if x["rollno"] == roll_no:
                found = True
        if found:
            print("!!! Student already exists !!!")
        else:
            name = input("Enter name: ")
            age = input("Enter age: ")
            record = {
                "rollno": roll_no,
                "name": name,
                "age": age
            }
            store(record)
            print("Student added successfully")

    elif option == "2":
        data = fetch()
        if data:
            for x in data:
                print("---SHOWING STUDENT DETAILS---")
                print("Roll Number:", x["rollno"])
                print("Name:", x["name"])
                print("Age:", x["age"])
                print("-------------")
        else:
            print("No Student Records Found")

    elif option == "3":
        roll_no = input("Enter Roll Number: ")
        data = fetch()
        found = False
        for x in data:
            if x["rollno"] == roll_no:
                x["name"] = input("Enter New Name: ")
                x["age"] = input("Enter New Age: ")
                found = True
        if found:
            file = open("db1.bat", "w")
            json.dump(data, file)
            file.close()
            print("Student Updated Successfully")
        else:
            print("Student Not Found")

    elif option == "4":
        roll_no = input("Enter Roll Number: ")
        data = fetch()
        found = False
        for x in data:
            if x["rollno"] == roll_no:
                data.remove(x)
                found = True
                break
        if found:
            file = open("db1.bat", "w")
            json.dump(data, file)
            file.close()
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    elif option == "5":
        print("-------Thank You-------")
        break
    else:
        print("Invalid option")