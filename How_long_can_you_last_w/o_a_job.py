#Financial Independent Calculator
#How long would you last without a job
while True:
    try:
        Savings = float(input("Please enter your savings: "))
        Expenses = float(input("Please enter your estimate monthly expenses: "))

    except ValueError:
        print("Please enter only numerical value.")
        continue
    break
Months = Savings / Expenses
Years = Months / 12



print(f"You can last {Months:.2f} months or {Years:.2f} years without a job")
