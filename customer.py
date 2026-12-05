def customer_menu():
    while True:
        print("\nCustomer Menu:")
        print("1. View Menu & Place Order")
        print("2. View Order Status")
        print("3. Send Feedback")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_menu()  # Call the view_menu function to display the menu
            place_order()  # Option to place an order after viewing the menu
        elif choice == "2":
            view_orders()  # Replace with actual implementation for order status
        elif choice == "3":
            send_feedback()  # Replace with actual implementation for sending feedback
        elif choice == "4":
            print("Logging out...")
            break
        else:
            print("Invalid choice, try again.")

def view_orders():
    with open("Data/orders.txt", "r") as file:
        print("\nOrders:")
        print(file.read())

def view_menu():
    with open("Data/menu.txt", "r") as file:
        print("\nMenu:")
        print(file.read())

def place_order():
    food_item = input("Enter food item: ")
    quantity = input("Enter quantity: ")

    with open("Data/orders.txt", "a") as file:
        file.write(f"{food_item},{quantity},Pending\n")
    print("Order placed successfully!")



def send_feedback():
    feedback = input("Enter your feedback: ")

    with open("Data/feedback.txt", "a") as file:
        file.write(f"{feedback}\n")
    print("Thank you for your feedback!")