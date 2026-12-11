correctUser = "student"
correctPass = "com4402"
attempts = 0

while attempts < 3:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correctUser and password == correctPass:
        print("Access Granted")
        break
    else:
        attempts = attempts + 1

        if attempts < 3:
            print("Try again")
        else:
            print("Account Locked")