#Financial Independent Calculator
#How long would you last without a job
Savings = int(input("Please enter your savings: "))
Expenses = int(input("Please enter your estimate monthly expenses: "))
Months = Savings/Expenses
Years = Months/12

print(f"You can last {Years:.2f} years without a job")
