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

def get_valid_name(current):
    while True:
        value = input(f"  Name [{current}]: ").strip()
        if not value:
            return current
        if not all(c.isalpha() or c.isspace() for c in value):
            print("  [!] Name must contain letters only.")
        elif len(value) < 2:
            print("  [!] Name is too short.")
        else:
            return value

def get_valid_age(current):
    while True:
        value = input(f"  Age [{current}]: ").strip()
        if not value:
            return current
        if not value.isdigit():
            print("  [!] Age must be a number.")
        elif not 18 <= int(value) <= 65:
            print("  [!] Age must be between 18 and 65.")
        else:
            return value

def get_valid_address(current):
    while True:
        value = input(f"  Address [{current}]: ").strip()
        if not value:
            return current
        if value.isdigit():
            print("  [!] Address cannot be numbers only.")
        elif len(value) < 5:
            print("  [!] Address is too short.")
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

def get_valid_message(field):
    while True:
        value = input(f"  Enter {field}: ").strip()
        if not value:
            print(f"  [!] {field} cannot be empty.")
        elif value.isdigit():
            print(f"  [!] {field} cannot be numbers only.")
        else:
            return value

# ─── LOGIN ─────────────────────────────────────────────────────

def employee_login():
    attempts = 0
    header("Employee Login")

    while attempts < 3:
        print(f"\n  Attempt {attempts + 1} of 3")
        email    = input("  Email    : ").strip()
        password = input("  Password : ").strip()

        if not email or not password:
            print("  [!] Email and password cannot be empty.")
            attempts += 1
            continue

        for emp in load_employees():
            if emp[0].startswith("E"):
                if emp[6].lower() == email.lower() and emp[7] == password:
                    print(f"\n  Welcome back, {emp[1]}!")
                    pause()
                    employee_menu(emp)
                    return

        attempts += 1
        if attempts < 3:
            print(f"  [!] Wrong credentials. {3 - attempts} attempt(s) left.")

    header("Access Denied")
    print("  Too many failed attempts. System terminated.")
    exit()

# ─── MENU ──────────────────────────────────────────────────────

def employee_menu(emp):
    while True:
        header(f"Welcome  {emp[1]}")
        print("  1. View Profile")
        print("  2. Edit Profile")
        print("  3. Reset Password")
        print("  4. Send Enquiry to Manager")
        print("  5. Send Suggestion to Manager")
        print("  6. Logout")
        divider()
        choice = input("  Enter choice (1-6): ").strip()

        if   choice == "1": view_profile(emp)
        elif choice == "2": emp = edit_profile(emp)
        elif choice == "3": emp = reset_password(emp)
        elif choice == "4": send_enquiry(emp)
        elif choice == "5": send_suggestion(emp)
        elif choice == "6":
            print(f"\n  Goodbye, {emp[1]}! See you soon.")
            divider()
            break
        else:
            print("  [!] Invalid choice. Enter 1 to 6.")
            pause()

# ─── VIEW PROFILE ──────────────────────────────────────────────

def view_profile(emp):
    header("My Profile")
    print(f"  ID          : {emp[0]}")
    print(f"  Name        : {emp[1]}")
    print(f"  Designation : {emp[2]}")
    print(f"  Age         : {emp[3]}")
    print(f"  Address     : {emp[4]}")
    print(f"  Salary      : RS {emp[5]}")
    print(f"  Email       : {emp[6]}")
    divider()
    pause()

# ─── EDIT PROFILE ──────────────────────────────────────────────

def edit_profile(emp):
    header("Edit Profile")
    print("  Press Enter to keep current value\n")

    new_name = get_valid_name(emp[1])
    new_age  = get_valid_age(emp[3])
    new_addr = get_valid_address(emp[4])

    records = load_employees()
    for e in records:
        if e[0] == emp[0]:
            e[1] = new_name
            e[3] = new_age
            e[4] = new_addr
            emp  = e
            break

    save_employees(records)
    print("\n  [✓] Profile updated successfully!")
    pause()
    return emp

# ─── RESET PASSWORD ────────────────────────────────────────────

def reset_password(emp):
    header("Reset Password")

    current = input("  Current password : ").strip()
    if current != emp[7]:
        print("  [!] Wrong current password.")
        pause()
        return emp

    new_pass = get_valid_password()
    confirm  = input("  Confirm password : ").strip()

    if new_pass != confirm:
        print("  [!] Passwords do not match.")
        pause()
        return emp

    records = load_employees()
    for e in records:
        if e[0] == emp[0]:
            e[7] = new_pass
            emp  = e
            break

    save_employees(records)
    print("\n  [✓] Password changed successfully!")
    pause()
    return emp

# ─── SEND ENQUIRY ──────────────────────────────────────────────

def send_enquiry(emp):
    header("Send Enquiry")
    message = get_valid_message("enquiry")
    time    = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(ENQUIRY_FILE, "a") as f:
        f.write(f"{emp[0]},{emp[1]},{time},{message}\n")
    print("\n  [✓] Enquiry sent!")
    pause()

# ─── SEND SUGGESTION ───────────────────────────────────────────

def send_suggestion(emp):
    header("Send Suggestion")
    message = get_valid_message("suggestion")
    time    = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(SUGGESTION_FILE, "a") as f:
        f.write(f"{emp[0]},{emp[1]},{time},{message}\n")
    print("\n  [✓] Suggestion sent!")
    pause()

