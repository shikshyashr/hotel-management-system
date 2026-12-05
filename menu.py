def add_menu_item():
    food_name = input("Enter food name: ")

    while True:
        try:
            price = float(input("Enter price: "))
            if price <= 0:
                print("Price should be greater than zero. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number for the price.")

    with open("Data/menu.txt", "a") as file:
        file.write(f"{food_name},{price}\n")
    print("Menu item added successfully!")