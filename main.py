from auth import register_user, login_user

while True:
    print("\nUSER AUTHENTICATION SYSTEM")
    print("1. Register")
    print("2. Login")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        register_user()

    elif choice == "2":
        login_user()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")