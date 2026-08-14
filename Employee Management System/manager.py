# Your Full Name
# Your TP Number

import os
import datetime

EMPLOYEE_FILE   = "employee.txt"
ENQUIRY_FILE    = "enquiries.txt"
SUGGESTION_FILE = "suggestions.txt"

# ─── DISPLAY ───────────────────────────────────────────────────

def divider():
    print("=" * 45)

def header(title):
    divider()
    print(f"   {title.upper()}")
    divider()

def pause():
    input("\nPress Enter to continue...")

# ─── FILE ──────────────────────────────────────────────────────

def load_employees():
    records = []
    if os.path.exists(EMPLOYEE_FILE):
        with open(EMPLOYEE_FILE, "r") as f:
            for line in f:
                data = line.strip().split(",")
                if len(data) == 8:
                    records.append(data)
    return records

def save_employees(records):
    with open(EMPLOYEE_FILE, "w") as f:
        for record in records:
            f.write(",".join(record) + "\n")

# ─── VALIDATION ────────────────────────────────────────────────

def get_valid_name(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Name{label}: ").strip()
        if not value and current:
            return current
        if not value:
            print("  [!] Name cannot be empty.")
        elif not all(c.isalpha() or c.isspace() for c in value):
            print("  [!] Name must contain letters only.")
        elif len(value) < 2:
            print("  [!] Name is too short.")
        else:
            return value

def get_valid_age(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Age{label}: ").strip()
        if not value and current:
            return current
        if not value.isdigit():
            print("  [!] Age must be a number.")
        elif not 18 <= int(value) <= 65:
            print("  [!] Age must be between 18 and 65.")
        else:
            return value

def get_valid_address(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Address{label}: ").strip()
        if not value and current:
            return current
        if not value:
            print("  [!] Address cannot be empty.")
        elif value.isdigit():
            print("  [!] Address cannot be numbers only.")
        elif len(value) < 5:
            print("  [!] Address is too short.")
        else:
            return value

def get_valid_email(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Email{label}: ").strip()
        if not value and current:
            return current
        if "@" not in value or "." not in value.split("@")[-1]:
            print("  [!] Invalid email. Example: name@company.com")
        else:
            return value

def get_valid_salary(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Salary{label}: ").strip()
        if not value and current:
            return current
        if not value.isdigit():
            print("  [!] Salary must be a number.")
        elif int(value) <= 0:
            print("  [!] Salary must be greater than 0.")
        else:
            return value

def get_valid_designation(current=""):
    while True:
        label = f" [{current}]" if current else ""
        value = input(f"  Designation{label}: ").strip()
        if not value and current:
            return current
        if not value:
            print("  [!] Designation cannot be empty.")
        elif value.isdigit():
            print("  [!] Designation cannot be numbers only.")
        else:
            return value

def get_valid_password():
    while True:
        value = input("  New password (min 6, letters + numbers): ").strip()
        if len(value) < 6:
            print("  [!] Password must be at least 6 characters.")
        elif value.isdigit():
            print("  [!] Password cannot be numbers only.")
        elif value.isalpha():
            print("  [!] Password must contain at least one number.")
        else:
            return value

# ─── GENERATE ID ───────────────────────────────────────────────

def generate_id(prefix):
    records  = load_employees()
    same     = [r for r in records if r[0].startswith(prefix)]
    if not same:
        return f"{prefix}001"
    last_id  = same[-1][0]
    number   = int(last_id[len(prefix):]) + 1
    return f"{prefix}{number:03d}"

# ─── DISPLAY RECORD ────────────────────────────────────────────

def display_record(r):
    print(f"  ID          : {r[0]}")
    print(f"  Name        : {r[1]}")
    print(f"  Designation : {r[2]}")
    print(f"  Age         : {r[3]}")
    print(f"  Address     : {r[4]}")
    print(f"  Salary      : RS {r[5]}")
    print(f"  Email       : {r[6]}")
    divider()

# ─── LOGIN ─────────────────────────────────────────────────────

def manager_login():
    attempts = 0
    header("Manager Login")

    while attempts < 3:
        print(f"\n  Attempt {attempts + 1} of 3")
        email    = input("  Email    : ").strip()
        password = input("  Password : ").strip()

        if not email or not password:
            print("  [!] Email and password cannot be empty.")
            attempts += 1
            continue

        for record in load_employees():
            if record[0].startswith("M"):
                if record[6].lower() == email.lower() and record[7] == password:
                    print(f"\n  Welcome, {record[1]}!")
                    pause()
                    manager_menu(record)
                    return

        attempts += 1
        if attempts < 3:
            print(f"  [!] Wrong credentials. {3 - attempts} attempt(s) left.")

    header("Access Denied")
    print("  Too many failed attempts. System terminated.")
    exit()

# ─── MENU ──────────────────────────────────────────────────────

def manager_menu(mgr):
    while True:
        header(f"Manager Menu  |  {mgr[1]}")
        print("  1. Add Employee")
        print("  2. View All Employees")
        print("  3. Search Employee")
        print("  4. Delete Employee")
        print("  5. View Enquiries")
        print("  6. View Suggestions")
        print("  7. Edit My Profile")
        print("  8. Reset My Password")
        print("  9. Logout")
        divider()
        choice = input("  Enter choice (1-9): ").strip()

        if   choice == "1": add_employee()
        elif choice == "2": view_all_employees()
        elif choice == "3": search_employee()
        elif choice == "4": delete_employee()
        elif choice == "5": view_enquiries()
        elif choice == "6": view_suggestions()
        elif choice == "7": mgr = edit_profile(mgr)
        elif choice == "8": mgr = reset_password(mgr)
        elif choice == "9":
            print(f"\n  Goodbye, {mgr[1]}!")
            divider()
            break
        else:
            print("  [!] Invalid choice. Enter 1 to 9.")
            pause()

# ─── ADD EMPLOYEE ──────────────────────────────────────────────

def add_employee():
    header("Add Employee")
    new_id   = generate_id("E")
    print(f"  Employee ID : {new_id} (auto generated)\n")

    name     = get_valid_name()
    desig    = get_valid_designation()
    age      = get_valid_age()
    address  = get_valid_address()
    salary   = get_valid_salary()
    email    = get_valid_email()
    password = get_valid_password()

    for r in load_employees():
        if r[6].lower() == email.lower():
            print("  [!] Email already exists. Employee not added.")
            pause()
            return

    record = [new_id, name, desig, age, address, salary, email, password]
    with open(EMPLOYEE_FILE, "a") as f:
        f.write(",".join(record) + "\n")

    print(f"\n  [✓] Employee {name} added! ID: {new_id}")
    pause()

# ─── VIEW ALL EMPLOYEES ────────────────────────────────────────

def view_all_employees():
    header("All Employees")
    records = [r for r in load_employees() if r[0].startswith("E")]

    if not records:
        print("  No employees found.")
        pause()
        return

    for r in records:
        display_record(r)

    print(f"  Total: {len(records)} employee(s) found.")
    pause()

# ─── SEARCH EMPLOYEE ───────────────────────────────────────────

def search_employee():
    header("Search Employee")
    print("  1. Search by Name")
    print("  2. Search by ID")
    print("  3. Search by Email")
    divider()
    choice = input("  Enter choice (1-3): ").strip()

    all_emp = [r for r in load_employees() if r[0].startswith("E")]

    if   choice == "1":
        keyword = input("  Enter name  : ").strip().lower()
        results = [r for r in all_emp if keyword in r[1].lower()]
    elif choice == "2":
        keyword = input("  Enter ID    : ").strip().upper()
        results = [r for r in all_emp if r[0] == keyword]
    elif choice == "3":
        keyword = input("  Enter email : ").strip().lower()
        results = [r for r in all_emp if keyword in r[6].lower()]
    else:
        print("  [!] Invalid choice.")
        pause()
        return

    if not results:
        print("\n  [!] No employee found.")
        pause()
        return

    print(f"\n  {len(results)} result(s) found:")
    divider()
    for r in results:
        display_record(r)
    pause()

# ─── DELETE EMPLOYEE ───────────────────────────────────────────

def delete_employee():
    header("Delete Employee")
    print("  1. Delete by Name")
    print("  2. Delete by ID")
    print("  3. Delete by Email")
    divider()
    choice = input("  Enter choice (1-3): ").strip()

    all_emp = [r for r in load_employees() if r[0].startswith("E")]

    if   choice == "1":
        keyword = input("  Enter name  : ").strip().lower()
        matches = [r for r in all_emp if keyword in r[1].lower()]
    elif choice == "2":
        keyword = input("  Enter ID    : ").strip().upper()
        matches = [r for r in all_emp if r[0] == keyword]
    elif choice == "3":
        keyword = input("  Enter email : ").strip().lower()
        matches = [r for r in all_emp if keyword in r[6].lower()]
    else:
        print("  [!] Invalid choice.")
        pause()
        return

    if not matches:
        print("\n  [!] No employee found.")
        pause()
        return

    print("\n  Employee found:")
    divider()
    for r in matches:
        display_record(r)

    confirm = input("  Confirm delete? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("  [!] Delete cancelled.")
        pause()
        return

    all_data = load_employees()
    updated  = [r for r in all_data if r not in matches]
    save_employees(updated)
    print("\n  [✓] Employee deleted successfully!")
    pause()

# ─── VIEW ENQUIRIES ────────────────────────────────────────────

def view_enquiries():
    header("Employee Enquiries")

    if not os.path.exists(ENQUIRY_FILE):
        print("  No enquiries found.")
        pause()
        return

    with open(ENQUIRY_FILE, "r") as f:
        lines = f.readlines()

    if not lines:
        print("  No enquiries found.")
        pause()
        return

    for line in lines:
        data = line.strip().split(",", 3)
        if len(data) == 4:
            print(f"  ID      : {data[0]}")
            print(f"  Name    : {data[1]}")
            print(f"  Time    : {data[2]}")
            print(f"  Message : {data[3]}")
            divider()

    print(f"  Total: {len(lines)} enquirie(s).")
    pause()

# ─── VIEW SUGGESTIONS ──────────────────────────────────────────

def view_suggestions():
    header("Employee Suggestions")

    if not os.path.exists(SUGGESTION_FILE):
        print("  No suggestions found.")
        pause()
        return

    with open(SUGGESTION_FILE, "r") as f:
        lines = f.readlines()

    if not lines:
        print("  No suggestions found.")
        pause()
        return

    for line in lines:
        data = line.strip().split(",", 3)
        if len(data) == 4:
            print(f"  ID      : {data[0]}")
            print(f"  Name    : {data[1]}")
            print(f"  Time    : {data[2]}")
            print(f"  Message : {data[3]}")
            divider()

    print(f"  Total: {len(lines)} suggestion(s).")
    pause()

# ─── EDIT PROFILE ──────────────────────────────────────────────

def edit_profile(mgr):
    header("Edit My Profile")
    print("  Press Enter to keep current value\n")

    new_name  = get_valid_name(mgr[1])
    new_age   = get_valid_age(mgr[3])
    new_addr  = get_valid_address(mgr[4])
    new_email = get_valid_email(mgr[6])

    records = load_employees()
    for r in records:
        if r[0] == mgr[0]:
            r[1] = new_name
            r[3] = new_age
            r[4] = new_addr
            r[6] = new_email
            mgr   = r
            break

    save_employees(records)
    print("\n  [✓] Profile updated successfully!")
    pause()
    return mgr

# ─── RESET PASSWORD ────────────────────────────────────────────

def reset_password(mgr):
    header("Reset Password")

    current = input("  Current password : ").strip()
    if current != mgr[7]:
        print("  [!] Wrong current password.")
        pause()
        return mgr

    new_pass = get_valid_password()
    confirm  = input("  Confirm password : ").strip()

    if new_pass != confirm:
        print("  [!] Passwords do not match.")
        pause()
        return mgr

    records = load_employees()
    for r in records:
        if r[0] == mgr[0]:
            r[7] = new_pass
            mgr   = r
            break

    save_employees(records)
    print("\n  [✓] Password reset successfully!")
    pause()
    return mgr