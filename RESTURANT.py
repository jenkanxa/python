import os

menu = {
    "Burger": (180, "Fast Food"),
    "Pizza": (250, "Fast Food"),
    "Pasta": (150, "Fast Food"),
    "Samosa": (25, "Fast Food"),
    "Allo Paratha": (40, "Fast Food"),
    "Sproud": (45, "Proteins"),

    "Vanila Shake": (100, "Drinks"),
    "Coke": (50, "Drinks"),
    "Coffe": (50, "Drinks")
}

categories = {"Fast Food", "Drinks", "Proteins"}
orders = []

while True:
    os.system('cls')

    print("===== RESTAURANT MIS =====")
    print("1. Restaurant")
    print("2. Customer")
    print("3. Exit")

    choice = input("Enter Your Choice: ")

    # RESTAURANT
    if choice == "1":

        while True:
            os.system('cls')

            print("===== RESTAURANT =====")
            print("1. Show Menu")
            print("2. Edit Menu")
            print("3. Bill")
            print("4. View Customer Orders")
            print("5. Exit")

            option = input("Enter Your Choice: ")

            if option == "1":
                for x, y in menu.items():
                    print(x, "Price:", y[0], "Category:", y[1])

            elif option == "2":
                print("1. Add Food")
                print("2. Update Food Price")
                print("3. Delete Food")

                edit = input("Enter Your Choice: ")

                if edit == "1":
                    food = input("Enter Food Name: ")

                    if food in menu:
                        print("Food Already Exists")
                    else:
                        price = int(input("Enter Price: "))
                        category = input("Enter Category: ")

                        menu[food] = (price, category)
                        categories.add(category)

                        print("Food Added Successfully")

                elif edit == "2":
                    food = input("Enter Food Name: ")

                    if food in menu:
                        price = int(input("Enter New Price: "))
                        menu[food] = (price, menu[food][1])
                        print("Price Updated Successfully")
                    else:
                        print("Food Not Found")

                elif edit == "3":
                    food = input("Enter Food Name: ")

                    if food in menu:
                        menu.pop(food)
                        print("Food Deleted Successfully")
                    else:
                        print("Food Not Found")

                else:
                    print("Invalid Option")

            elif option == "3":
                if orders == []:
                    print("No Bills Found")
                else:
                    for order in orders:
                        print("Customer:", order["customer"])

                        for item in order["items"]:
                            amount = item[1] * item[2]
                            print(item[0], "Qty:", item[1],
                                  "Amount:", amount)

                        print("Total Bill: Rs.", order["total"])

            elif option == "4":
                if orders == []:
                    print("No Orders Found")
                else:
                    print("Total Orders:", len(orders))

                    for order in orders:
                        print("Customer:", order["customer"])

                        for item in order["items"]:
                            print(item[0], "Quantity:", item[1])

                        print("Total Bill:", order["total"])

            elif option == "5":
                break

            else:
                print("Invalid Option")

            input("Press Enter to Continue...")

    # CUSTOMER
    elif choice == "2":

        cart = []

        while True:
            os.system('cls')

            print("===== CUSTOMER SOFTWARE =====")
            print("1. Show Menu")
            print("2. Add Food")
            print("3. Bill and Total")
            print("4. Exit")

            option = input("Enter Your Choice: ")

            if option == "1":
                for x, y in menu.items():
                    print(x, "Price:", y[0])

            elif option == "2":
                food = input("Enter Food Name: ")

                if food in menu:
                    quantity = int(input("Enter Quantity: "))

                    cart.append((food, quantity, menu[food][0]))
                    print("Food Added Successfully")
                else:
                    print("Food Not Found")

            elif option == "3":
                if cart == []:
                    print("No Food Selected")
                else:
                    total = 0

                    for item in cart:
                        amount = item[1] * item[2]
                        total = total + amount

                        print(item[0], "Qty:", item[1],
                              "Amount:", amount)

                    print("--------------------")
                    print("Total Bill: Rs.", total)

                    name = input("Enter Customer Name: ")

                    orders.append({
                        "customer": name,
                        "items": cart,
                        "total": total
                    })

                    print("Order Placed Successfully!")
                    print("Thank You", name)

                    cart = []

            elif option == "4":
                break

            else:
                print("Invalid Option")

            input("Press Enter to Continue...")

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Option")
        

