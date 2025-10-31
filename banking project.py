class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount <= 0:
            print("⚠️ Amount must be greater than 0.")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited: ₹{amount}")
        print(f"✅ ₹{amount} deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("⚠️ Amount must be greater than 0.")
            return
        if amount > self.balance:
            print("❌ Insufficient balance.")
        else:
            self.balance -= amount
            self.transaction_history.append(f"Withdrew: ₹{amount}")
            print(f"✅ ₹{amount} withdrawn successfully.")

    def show_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")

    def show_transactions(self):
        if not self.transaction_history:
            print("📄 No transactions yet.")
        else:
            print("📜 Transaction History:")
            for transaction in self.transaction_history:
                print(" -", transaction)

def main():
    print("🏦 Welcome to Python Bank!")
    name = input("Enter your name to create a bank account: ")
    account = BankAccount(name)
    print(f"🎉 Account created for {name}!\n")

    while True:
        print("\n------ MENU ------")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Show Balance")
        print("4. Show Transaction History")
        print("5. Exit")
        choice = input("Select an option (1-5): ")

        if choice == '1':
            amount = float(input("Enter amount to deposit: ₹"))
            account.deposit(amount)
        elif choice == '2':
            amount = float(input("Enter amount to withdraw: ₹"))
            account.withdraw(amount)
        elif choice == '3':
            account.show_balance()
        elif choice == '4':
            account.show_transactions()
        elif choice == '5':
            print(f"👋 Thank you for banking with us, {account.name}!")
            break
        else:
            print("⚠️ Invalid choice. Please select 1-5.")
if __name__ == '__main__':
    main()