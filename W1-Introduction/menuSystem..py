choice = ""

while choice != "4":
    print("\n1. Add Record")
    print("2. View Records")
    print("3. Delete Record")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add Record")
    elif choice == "2":
        print("View Records")
    elif choice == "3":
        print("Delete Record")
    elif choice == "4":
        print("Goodbye")
    else:
        print("Invalid choice. Try again")