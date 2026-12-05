def chef_menu():
    while True:
        print("\nChef Menu:")
        print("1. View Orders")
        print("2. Update Order Status")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_orders()
        elif choice == "2":
            update_order_status()
        elif choice == "3":
            print("Logging out...")
            break
        else:
            print("Invalid choice, try again.")

def view_orders():
    with open("Data/orders.txt", "r") as file:
        print("\nOrders:")
        print(file.read())

def update_order_status():
    order_id = input("Enter Order ID to update: ")
    new_status = input("Enter new status (In Progress/Completed): ")

    orders = []
    with open("Data/orders.txt", "r") as file:
        orders = file.readlines()

    with open("Data/orders.txt", "w") as file:
        for order in orders:
            data = order.strip().split(",")
            if data[0] == order_id:
                file.write(f"{order_id},{data[1]},{data[2]},{new_status}\n")
            else:
                file.write(order)
    print("Order status updated!")
