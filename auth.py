def login():
    attempts = 3
    while attempts > 0:
        username = input("Enter username: ")
        password = input("Enter password: ")

        with open("Data/users.txt", "r") as file:
            users = file.readlines()
            for user in users:
                user_info = user.strip().split(",")
                if username == user_info[0] and password == user_info[1]:
                    print(f"Login successful! Welcome {username}.")
                    return user_info[2]  # Return role (Admin, Manager, Chef, Customer)

        attempts -= 1
        print(f"Incorrect login. {attempts} attempts left.")

    print("Maximum attempts reached. Exiting system.")
    return None
