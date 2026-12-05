# Restaurant Management System

A console-based Hotel/Restaurant Management System implemented in Python. The application uses role-based menus and text files for data storage. It includes features for administrators, managers, chefs, and customers.

The project also contains `Hotel-Management-System (DB).pptx`, a database and systems presentation covering database concepts, DBMS advantages, normalization, business rules, ER modeling, and SQL.

## Features

- Role-based login for Admin, Manager, Chef, and Customer
- Three login attempts before the application exits
- Admin access to sales reports and customer feedback
- Manager access to ingredient requests and menu management
- Chef access to order records and order-status updates
- Customer access to menu viewing, order placement, order status, and feedback
- Text-file-based storage with no external database dependency

## Roles

| Role | Available actions |
|---|---|
| Admin | View sales report and customer feedback |
| Manager | Add menu items and view ingredient requests |
| Chef | View orders and update order status |
| Customer | View the menu, place orders, view orders, and submit feedback |

## Requirements

- Python 3
- A terminal or command prompt
- No third-party Python packages

## Setup

The source code currently expects a `Data/` directory with the following files:

```text
Data/
├── users.txt
├── menu.txt
├── orders.txt
├── feedback.txt
├── ingredients.txt
└── sales.txt
```

Create the directory and copy the existing text files into it:

```powershell
New-Item -ItemType Directory -Force Data
Copy-Item menu.txt, orders.txt, feedback.txt, ingredients.txt, sales.txt Data\
```

Create `Data/users.txt` because it is not included in the current project. Each line must use this comma-separated format:

```text
username,password,Role
```

Example:

```text
admin1,admin123,Admin
manager1,manager123,Manager
chef1,chef123,Chef
customer1,customer123,Customer
```

Then run the application from the project root:

```powershell
python main.py
```

Run the command while your terminal is in the folder containing `main.py`. The application resolves all data paths relative to the current working directory.

## Data Formats

| File | Format |
|---|---|
| `users.txt` | `username,password,Role` |
| `menu.txt` | `food_name,price` |
| `orders.txt` | `food_item,quantity,status` |
| `feedback.txt` | One feedback sentence per line |
| `ingredients.txt` | `ingredient_name, quantity` |
| `sales.txt` | Free-form sales summary text |

## Project Structure

```text
.
├── main.py                              Application entry point
├── auth.py                              Login and role authentication
├── admin.py                            Admin menu and reports
├── manager.py                          Manager menu and ingredient requests
├── chef.py                             Chef menu and order updates
├── customer.py                         Customer menu, orders, and feedback
├── menu.py                             Menu-item creation
├── feedback.py                         Reserved feedback module
├── orders.py                           Reserved orders module
├── menu.txt                            Current menu data
├── orders.txt                          Current order data
├── feedback.txt                        Current feedback data
├── ingredients.txt                     Current ingredient data
├── sales.txt                           Current sales summary
├── Hotel-Management-System (DB).pptx   Database presentation
└── __init__.py                         Python package marker
```

## Known Project Layout Issue

The Python modules reference files under `Data/`, but the repository currently places `menu.txt`, `orders.txt`, `feedback.txt`, `ingredients.txt`, and `sales.txt` in the project root. They must be moved or copied to `Data/` before running the application.

There is also no `Data/users.txt` file in the repository. Login cannot succeed until it is created. The example credentials above are illustrative only; replace them with your own credentials.

## Application Flow

1. Start `main.py`.
2. Enter a username and password.
3. The role from `Data/users.txt` determines the menu shown.
4. Menu actions read or update the text files in `Data/`.
5. Choose the logout or exit option to leave the role menu.
