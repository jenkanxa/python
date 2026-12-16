import json

def fetch():
    file = open('db.bat','r+')
    data =  json.load(file)
    file.close()
    print(data)
    if data:
        return data
    else:
        return []


def store(record):
    data = fetch()
    file = open('db.bat','w+')
    # print(record)
    # print(data,type(data))
    data.append(record)
    json.dump(data,file)
    file.close() 

while True:
    input("press enter for continue")
    # os.system('cls')
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    option = input("Enter your choice: ")

    if option == "1":
        roll_no = input("Enter Roll Number")
        print(fetch())
        if roll_no in fetch():
            print("!!! Student already exists!!!")
        else:
            name = input("Enter  name")
            age = input("Enter age")
            data = {"rollno":roll_no,
                    "name":name, "age":age
                    }
            print("Student added succesfully")    

# print(fetch())

# store({"hi":"sanjeev"})