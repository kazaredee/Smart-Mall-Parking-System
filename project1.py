import json
import os

USER_FILE = "users.json"

# System Variables
currentUserRole = ""
currentUserName = ""

# Parking Variables
carParkedGateway = 0
carParkedPavilion = 0
carParkedLaLucia = 0

# Capacity Variables
capacityGateway = 250
capacityPavilion = 180
capacityLaLucia = 150

# Parking Fees
feeGateway = 15
feePavilion = 10
feeLaLucia = 12

# Revenue
revenueGateway = 0
revenuePavilion = 0
revenueLaLucia = 0

def loadUsers(): #helps permanantly save users
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as file:
            return json.load(file)
    return []

def saveUsers(users):
    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)

def start(): #beginning of the program
    print("===========================================")
    print("Welcome to SA Mall and Parking Services!")
    print("===========================================")

    print("1. New Account")
    print("2. Log into system")
    print("3. Exit System")

    choice = input("Choice: ")

    if choice == "1":
     registration()
    elif choice == "2":
     login()
    else:
        return


def registration(): #registration for new users
    print("===========================================")
    print("Register On The Parking System")
    print("===========================================")

    users = loadUsers()

    role = input("Select role: customer, manager, or owner: ").lower()
    if role not in ["customer", "manager", "owner"]:
        print("Invalid role. Please try again.")
        return registration()

    name = input("Please enter your name: ")
    password = input("Please enter your password: ")

    if len(password) < 8:
        print("Password must be 8 characters or more.")
        return registration()

    confirmPassword = input("Confirm your password: ")

    if password != confirmPassword:
        print("Passwords do not match.")
        return registration()

    for user in users:
        if user["name"] == name and user["role"] == role:
            print("This user already exists.")
            return start() #searching for user in Json file at the top (see line 30)

    users.append({
        "name": name,
        "password": password,
        "role": role
    }) #adds new user into user Json file

    saveUsers(users)

    print("Registration successful! Please login...")
    start()

def login(): #login system, if login details are registered then it will pass through
    global currentUserRole, currentUserName

    print("===========================================")
    print("Log Into System")
    print("===========================================")

    users = loadUsers()

    role = input("Enter your role: customer, manager, or owner: ").lower()
    name = input("Name: ")
    password = input("Password: ")

    for user in users:
        if user["name"] == name and user["password"] == password and user["role"] == role:
            currentUserRole = role
            currentUserName = name

            if "parkingHistory" not in user:
                user["parkingHistory"] = []
            if "paymentHistory" not in user:
                user["paymentHistory"] = []
            if "outstandingPayments" not in user:
                user["outstandingPayments"] = []

            saveUsers(users)

            print("Login successful! Welcome, " + role.capitalize() + " " + name + "!")

            if role == "customer":
                customerMenu()
            elif role == "manager":
                managerMallSelection()
            elif role == "owner":
                parkingReport()
            return

    print("Incorrect login details. Please try again.")
    start()

def customerMenu(): #customerMenu allows users to choose what they want
    while True:
        print("===========================================")
        print("Customer Menu")
        print("===========================================")
        print("1. Park at a mall")
        print("2. View outstanding payments")
        print("3. View payment history")
        print("4. View parking history")
        print("5. Logout")

        choice = input("Choice: ")

        if choice == "1":
            mallSelection()
        elif choice == "2":
            seeOutstandingPayments()
        elif choice == "3":
            seePaymentHistory()
        elif choice == "4":
            viewParkingHistory()
        elif choice == "5":
            start()
            break
        else:
            print("Invalid choice. Please try again.")

def getCurrentUser():
    users = loadUsers()

    for user in users:
        if user["name"] == currentUserName and user["role"] == currentUserRole:
            return user, users

    return None, users


def seeOutstandingPayments(): #if users(customers) did not pay, this will appear in this function.
    user, users = getCurrentUser()

    print("===========================================")
    print("Outstanding Payments")
    print("===========================================")

    if len(user["outstandingPayments"]) == 0:
        print("You have no outstanding payments.")
    else:
        for payment in user["outstandingPayments"]:
            print(payment)


def seePaymentHistory(): #allows users(customers) to see their payment history
    user, users = getCurrentUser()

    print("===========================================")
    print("Payment History")
    print("===========================================")

    if len(user["paymentHistory"]) == 0:
        print("You have no payment history.")
    else:
        for payment in user["paymentHistory"]:
            print(payment)


def viewParkingHistory(): #allows users(customers) to see their parking history
    user, users = getCurrentUser()

    print("===========================================")
    print("Parking History")
    print("===========================================")

    if len(user["parkingHistory"]) == 0:
        print("You have no parking history.")
    else:
        for parking in user["parkingHistory"]:
            print(parking)

def managerMallSelection():
    print("Which mall do you manage?")
    print("1. Gateway Theatre of Shopping")
    print("2. Pavilion Shopping Centre")
    print("3. La Lucia Mall")

    mall = input("Choice: ")

    if mall == "1" or mall == "1.":
        gtosReport()
    elif mall == "2" or mall == "2.":
        pavReport()
    elif mall == "3" or mall == "3.":
        laLuciaReport()
    else:
        print("Invalid choice.")
        managerMallSelection()

def mallSelection():
    while True:
        print("===========================================")
        print("Select a mall:")
        print("1. Gateway Theatre of Shopping")
        print("2. Pavilion Shopping Centre")
        print("3. La Lucia Mall")
        print("4. Back to Customer Menu")
        print("===========================================")

        selection = input("Choice: ")

        if selection == "1" or selection == "1.":
            gateway()
            break
        elif selection == "2" or selection == "2.":
            pavilion()
            break
        elif selection == "3" or selection == "3.":
            laLucia()
            break
        elif selection == "4" or selection == "4.":
            customerMenu()
            break
        else:
            print("Invalid input. Please try again.")

def gateway():
    global carParkedGateway, capacityGateway, revenueGateway

    user, users = getCurrentUser()

    while True:
        print("===========================================")
        print("Gateway Theatre of Shopping")
        print("1. Park car")
        print("2. Back to Customer Menu")
        print("===========================================")

        parked = input("Choice: ")

        if parked == "1" or parked == "1.":
            carParkedGateway += 1
            capacityGateway -= 1

            hours = int(input("How many hours did you park? "))

            priceOwedGateway = feeGateway

            user["parkingHistory"].append(
                "Gateway: Parked for " + str(hours) + " hour(s)."
            )

            print("You owe R" + str(priceOwedGateway) + " for parking.")

            print("Would you like to pay?")
            print("1. Yes")
            print("2. No")

            payment = input("Choice: ")

            if payment == "1" or payment == "1.":
                revenueGateway += priceOwedGateway

                user["paymentHistory"].append(
                    "Paid R" + str(priceOwedGateway) + " at Gateway."
                )

                print("Payment successful.")
                print("You owe R0.")

            elif payment == "2" or payment == "2.":
                user["outstandingPayments"].append(
                    "Outstanding R" + str(priceOwedGateway) + " at Gateway."
                )

                print("Payment added to outstanding payments.")

            saveUsers(users)

            print("Returning to main menu...")
            start()
            break

        elif parked == "2" or parked == "2.":
            customerMenu()
            break

        else:
            print("Invalid choice. Please try again.")

def pavilion():
    global carParkedPavilion, capacityPavilion, revenuePavilion

    user, users = getCurrentUser()

    while True:
        print("===========================================")
        print("Pavilion Shopping Centre")
        print("1. Park car")
        print("2. Back to Customer Menu")
        print("===========================================")

        parked = input("Choice: ")

        if parked == "1" or parked == "1.":
            carParkedPavilion += 1
            capacityPavilion -= 1

            hours = int(input("How many hours did you park? "))
            priceOwedPavilion = 10 * hours

            user["parkingHistory"].append("Pavilion: Parked for " + str(hours) + " hour(s).")
            print("You owe R" + str(priceOwedPavilion))

            print("Would you like to pay?")
            print("1. Yes")
            print("2. No")
            payment = input("Choice: ")

            if payment == "1" or payment == "1.":
                revenuePavilion += priceOwedPavilion
                user["paymentHistory"].append("Paid R" + str(priceOwedPavilion) + " at Pavilion.")
                print("Payment successful.")
            else:
                user["outstandingPayments"].append("Outstanding R" + str(priceOwedPavilion) + " at Pavilion.")
                print("Payment added to outstanding payments.")

            saveUsers(users)
            start()
            break

        elif parked == "2" or parked == "2.":
            customerMenu()
            break

        else:
            print("Invalid choice.")

def laLucia():
    global carParkedLaLucia, capacityLaLucia, revenueLaLucia

    user, users = getCurrentUser()

    while True:
        print("===========================================")
        print("La Lucia Mall")
        print("1. Park car")
        print("2. Back to Customer Menu")
        print("===========================================")

        parked = input("Choice: ")

        if parked == "1" or parked == "1.":
            carParkedLaLucia += 1
            capacityLaLucia -= 1

            hours = int(input("How many hours did you park? "))

            normalPrice = feeLaLucia * hours

            if normalPrice > 60:
                priceOwedLaLucia = 60
            else:
                priceOwedLaLucia = normalPrice

            user["parkingHistory"].append("La Lucia: Parked for " + str(hours) + " hour(s).")

            print("Normal price: R" + str(normalPrice))
            print("Your Price after daily cap: R" + str(priceOwedLaLucia))

            print("Would you like to pay?")
            print("1. Yes")
            print("2. No")
            payment = input("Choice: ")

            if payment == "1" or payment == "1.":
                revenueLaLucia += priceOwedLaLucia
                user["paymentHistory"].append("Paid R" + str(priceOwedLaLucia) + " at La Lucia.")
                print("Payment successful.")
            else:
                user["outstandingPayments"].append("Outstanding R" + str(priceOwedLaLucia) + " at La Lucia.")
                print("Payment added to outstanding payments.")

            saveUsers(users)
            start()
            break

        elif parked == "2" or parked == "2.":
            customerMenu()
            break

        else:
            print("Invalid choice.")

# Manager's Report to manage operations
def gtosReport(): #Gateway Theatre of Shopping
    print("===========================================")
    print("Daily Manager Report: Gateway Theatre of Shopping Results")
    print("===========================================")
    print("")
    print("Cars Parked:                     " + str(carParkedGateway))
    print("Current Capacity:                " + str(capacityGateway))

def pavReport(): #Pavilion
    print("===========================================")
    print("Daily Manager Report: Pavilion Results")
    print("===========================================")
    print("")
    print("Cars Parked:                     " + str(carParkedPavilion))
    print("Current Capacity:                " + str(capacityPavilion))

def laLuciaReport():
    print("===========================================")
    print("Daily Manager Report: La Lucia Results")
    print("===========================================")
    print("")
    print("Cars Parked:                     " + str(carParkedLaLucia))
    print("Current Capacity:                " + str(capacityLaLucia))

#Owners Report - allows owners to see how their parkings did throughout the while
def parkingReport():
    print("===========================================")
    print("Owner Parking Report:")
    print("===========================================")
    print("")
    print("Malls:")
    print("Gateway Theatre of Shopping     |     Pavilion     |     La Lucia     |")
    print("Cars Parked")
    print("           " + str(carParkedGateway) + "                 |        " + str(carParkedPavilion) + "          |       " + str(carParkedLaLucia) + "          |")
    print("Capacity:")
    print("           " + str(capacityGateway) + "                 |        " + str(capacityPavilion) + "          |       " + str(capacityLaLucia) + "          |")
    print("Revenue Made:")
    print("           " + str(revenueGateway) + "                 |        " + str(revenuePavilion) + "          |       " + str(revenueLaLucia) + "          |")

start()

