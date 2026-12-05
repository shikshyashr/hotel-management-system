from auth import login
from admin import admin_menu
from manager import manager_menu
from chef import chef_menu
from customer import customer_menu


def main():
    print("Welcome to Restaurant Management System")
    role = login()  # Authenticate user and get the22ir role

    if role == "Admin":
        admin_menu()
    elif role == "Manager":
        manager_menu()
    elif role == "Chef":
        chef_menu()
    elif role == "Customer":
        customer_menu()
    else:
        print("Exiting system.")

if __name__ == "__main__":
    main()
