balance = 10000

while True:
    try:
        withdrawal_amount = int(input("Enter amount to withdraw: "))

        if withdrawal_amount <= 0:
            raise ValueError("Invalid amount. Try again.")

        if withdrawal_amount > balance:
            raise ValueError("Insufficient balance. Try again.")

        balance -= withdrawal_amount
        print("Withdrawal is successful")
        print("Remaining Balance:", balance)
        break

    except ValueError as e:
        print("Error:", e)
