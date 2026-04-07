import sys

class Customer:
    bank_name = "State Bank of India"

    def __init__(self, name):
        self.name = name
        self.balance = 1000
        print(f"\nWelcome {self.name}")
        print(f"Account created with balance ₹{self.balance}")

    # Deposit
    def deposit(self, amount):
        self.balance += amount
        print(f"\n✅ ₹{amount} Deposited Successfully")
        print(f"Account Name   : {self.name}")
        print(f"Account Balance: ₹{self.balance}")

    # Withdraw
    def withdraw(self, amount):
        if amount > self.balance:
            print("\n❌ Insufficient Balance")
            return False
        else:
            self.balance -= amount
            print(f"\n✅ ₹{amount} Withdrawn Successfully")
            print(f"Account Name   : {self.name}")
            print(f"Account Balance: ₹{self.balance}")
            return True

    # Transfer
    def transfer(self, amount, target):
        print(f"\n--- Transfer ₹{amount} from {self.name} to {target.name} ---")
        if self.withdraw(amount):
            target.deposit(amount)
            print("✅ Transfer Successful!")
        else:
            print("❌ Transfer Failed")

    # Show Details
    def show_details(self):
        print(f"Account Name   : {self.name}")
        print(f"Account Balance: ₹{self.balance}")


# ---------------- MAIN PROGRAM ---------------- #

print("Welcome to", Customer.bank_name)

# Create 2 accounts
name1 = input("Enter First Account Name: ")
customer1 = Customer(name1)

name2 = input("Enter Second Account Name: ")
customer2 = Customer(name2)

# Menu
while True:
    print("\n===== Banking Menu =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transfer")
    print("5. Exit")

    choice = int(input("Choose Your Menu: "))

    if choice == 1:
        acc = int(input("1. First Account  2. Second Account: "))
        amount = float(input("Enter Deposit Amount: ₹"))

        if acc == 1:
            customer1.deposit(amount)
        elif acc == 2:
            customer2.deposit(amount)
        else:
            print("❌ Invalid Account Choice")

    elif choice == 2:
        acc = int(input("1. First Account  2. Second Account: "))
        amount = float(input("Enter Withdraw Amount: ₹"))

        if acc == 1:
            customer1.withdraw(amount)
        elif acc == 2:
            customer2.withdraw(amount)
        else:
            print("❌ Invalid Account Choice")

    elif choice == 3:
        print("\n===== Account Details =====")
        customer1.show_details()
        print("---------------------------")
        customer2.show_details()

    elif choice == 4:
        print("Transfer From:")
        from_acc = int(input("1. First Account  2. Second Account: "))
        amount = float(input("Enter Transfer Amount: ₹"))

        if from_acc == 1:
            customer1.transfer(amount, customer2)
        elif from_acc == 2:
            customer2.transfer(amount, customer1)
        else:
            print("❌ Invalid Account Choice")

    elif choice == 5:
        print(f"\nThank You for Banking with {Customer.bank_name}")
        sys.exit()

    else:
        print("❌ Invalid Choice")