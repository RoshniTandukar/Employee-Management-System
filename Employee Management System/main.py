# Main Program
# All Group Members Names and TP Numbers

import boss
import employee
import manager

# ─── DISPLAY ───────────────────────────────────────────────────

def divider():
    print("=" * 45)

def header(title):
    divider()
    print(f"   {title.upper()}")
    divider()

# ─── MANAGER (coming soon) ─────────────────────────────────────

def manager_login():
    header("Manager Login")
    manager.manager_login()
# ─── MAIN MENU ─────────────────────────────────────────────────

def main_menu():
    while True:
        header("Employee Management System")
        print("  1. Boss Login")
        print("  2. Manager Login")
        print("  3. Employee Login")
        print("  4. Exit")
        divider()
        choice = input("  Enter choice (1-4): ").strip()

        if   choice == "1": boss.boss_login()
        elif choice == "2": manager_login()
        elif choice == "3": employee.employee_login()
        elif choice == "4":
            divider()
            print("  Thank you for using the system. Goodbye!")
            divider()
            break
        else:
            print("  [!] Invalid choice. Enter 1 to 4.")

# ─── MAIN ──────────────────────────────────────────────────────

if __name__ == "__main__":
    main_menu()