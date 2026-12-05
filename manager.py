from menu import add_menu_item

def manager_menu():
    while True:
        print("\nManager Menu:")
        print("1. Manage Menu")
        print("2. View Ingredient Requests")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_menu_item()
        elif choice == "2":
            view_ingredient_requests()
        elif choice == "3":
            print("Logging out...")
            break
        else:
            print("Invalid choice, try again.")

def view_ingredient_requests():
    with open("Data/ingredients.txt", "r") as file:
        print("\nIngredient Requests:")
        print(file.read())
