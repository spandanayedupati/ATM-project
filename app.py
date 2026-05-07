# Simple ATM Project in Python

balance = 10000
pin = "1234"

print("====== Welcome to Python ATM ======")

user_pin = input("Enter Your PIN: ")

if user_pin == pin:

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        # Check Balance
        if choice == "1":
            print("Your Balance is:", balance)

        # Deposit
        elif choice == "2":
            amount = float(input("Enter Deposit Amount: "))
            balance += amount
            print("Amount Deposited Successfully")
            print("Updated Balance:", balance)

        # Withdraw
        elif choice == "3":
            amount = float(input("Enter Withdraw Amount: "))

            if amount <= balance:
                balance -= amount
                print("Please collect your cash")
                print("Remaining Balance:", balance)
            else:
                print("Insufficient Balance")

        # Exit
        elif choice == "4":
            print("Thank You for Using ATM")
            break

        else:
            print("Invalid Choice")

else:
    print("Wrong PIN")