accounts = {
    101: ["Amar", 5000],
    102: ["Sara", 3000],
}
transactions = []

while True:
    print("====SMART BANKING SYSTEM====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. View Transactions")
    print("5. View Active Accounts")
    print("6. Exit")

    choice = input("Enter your option: ").strip()

    if choice == "1":
        acc = int(input("Enter your account number: "))
        if acc in accounts:
            print("Name:", accounts[acc][0])
            print("Balance:", accounts[acc][1])
        else:
            print("Account not found!")

    elif choice == "2":
        acc = int(input("Enter your account number: "))
        if acc in accounts:
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                accounts[acc][1] += amount
                transactions.append((acc, "Deposit", amount))
                print("Deposit successful!")
            else:
                print("Invalid amount")
        else:
            print("Account not found.")

    elif choice == "3":
        acc = int(input("Enter your account number: "))
        if acc in accounts:
            amount = int(input("Enter withdraw amount: "))
            if 0 < amount <= accounts[acc][1]:
                accounts[acc][1] -= amount
                transactions.append((acc, "Withdraw", amount))
                print("Withdraw Successful")
            else:
                print("Insufficient funds or invalid amount!")
        else:
            print("Account not found")

    elif choice == "4":
        print("Transaction History")
        for t in transactions:
            print(t)

    elif choice == "5":
        print("Active accounts")
        for acc, details in accounts.items():
            print(f"{acc}: {details[0]} (Balance: {details[1]})")

    elif choice == "6":
        print("Thank you for using Smart Bank.")
        break

    else:
        print("Invalid choice.")
