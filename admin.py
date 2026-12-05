def admin_menu():
    while True:
        print("\nAdmin Menu:")
        print("1. View Sales Report")
        print("2. View Feedback")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_sales_report()
        elif choice == "2":
            view_feedback()
        elif choice == "3":
            print("Logging out...")
            break
        else:
            print("Invalid choice, try again.")

def view_sales_report():
    with open("Data/sales.txt", "r") as file:
        print("\nSales Report:")
        print(file.read())

def view_feedback():
    with open("Data/feedback.txt", "r") as file:
        print("\nCustomer Feedback:")
        print(file.read())
