# wap for an ATM machine that accepts a withdrawal and checks if the amt is a multiple of 100 .
# must not exceed the balance . 
# Minimum balance after withdrawl must be 500.

balance = 5000
amount = int(input("Enter the amount to withdraw: "))

if amount >= balance or balance - amount <= 500 or amount % 100 != 0:
    print("Withdrawl not allowed!")
else:
    balance - amount
    print("Withdrawl Successful")
    print("Amount Remaining",balance)