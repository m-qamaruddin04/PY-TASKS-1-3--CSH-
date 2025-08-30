def atm_machine():
    PIN = "1234"
    balance = 1000  # initial balance

    # Step 1: PIN authentication
    entered_pin = input("Enter your PIN: ")
    if entered_pin != PIN:
        print("❌ Incorrect PIN. Access denied!")
        return

    print("✅ PIN accepted. Welcome to the ATM!")

    # Step 2: ATM Menu
    while True:
        print("\n===== 🏦 ATM Menu =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        # Check Balance
        if choice == "1":
            print(f"💰 Your current balance is: ${balance}")

        # Deposit Money
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print(f"✅ Deposited ${amount}. New balance: ${balance}")
            else:
                print("❌ Invalid deposit amount!")

        # Withdraw Money
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= 0:
                print("❌ Invalid withdrawal amount!")
            elif amount > balance:
                print("❌ Insufficient balance!")
            else:
                balance -= amount
                print(f"✅ Withdrawn ${amount}. New balance: ${balance}")

        # Exit
        elif choice == "4":
            print("👋 Thank you for using the ATM. Goodbye!")
            break

        # Invalid Choice
        else:
            print("❌ Invalid choice. Please try again!")

# Run program
atm_machine()
