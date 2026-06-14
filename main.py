import os
import json

DATA_FILE = "bank_data.json"

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    pin = input("Create a PIN. You start with $1000: ")
    data = {
        "pin": pin,
        "balance": 1000
    }
    save_data(data)
    return data

def login(data):
    attempts = 3

    while attempts > 0:
        entered_pin = input("Enter your PIN: ")

        if entered_pin == data["pin"]:
            print("Login successful!")
            return True

        attempts -= 1
        print(f"Wrong PIN. Attempts left: {attempts}")

    print("Too many failed attempts.")
    return False

def reset_pin(data):
    old_pin = input("Enter your current PIN: ")

    if old_pin != data["pin"]:
        print("Wrong PIN. Cannot reset.")
        return

    new_pin = input("Enter your new PIN: ")
    data["pin"] = new_pin
    save_data(data)
    print("PIN reset successfully!")

def check_balance(data):
    print(f"Your balance is: ${data['balance']:.2f}")

def deposit(data):
    amount = float(input("Enter deposit amount: "))

    if amount <= 0:
        print("Amount must be positive.")
        return

    data["balance"] += amount
    save_data(data)
    print(f"Deposited ${amount:.2f}")

def withdraw(data):
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Amount must be positive.")
        return

    if amount > data["balance"]:
        print("Insufficient funds!")
        return

    data["balance"] -= amount
    save_data(data)
    print(f"Withdrew ${amount:.2f}")

def main_menu():
    data = load_data()

    if not login(data):
        return

    while True:
        clear_screen()
        print("Welcome to the Banking System")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Reset PIN")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            check_balance(data)
        elif choice == "2":
            deposit(data)
        elif choice == "3":
            withdraw(data)
        elif choice == "4":
            reset_pin(data)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

        input("Press Enter to continue...")

if __name__ == "__main__":
    main_menu()
