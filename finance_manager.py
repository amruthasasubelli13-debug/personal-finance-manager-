
print("===== PERSONAL FINANCE MANAGER =====")

income = float(input("Enter your monthly income: ₹"))

rent = float(input("Enter rent expenses: ₹"))
food = float(input("Enter food expenses: ₹"))
travel = float(input("Enter travel expenses: ₹"))
other = float(input("Enter other expenses: ₹"))

total_expenses = rent + food + travel + other

savings = income - total_expenses

print("\n===== MONTHLY FINANCIAL REPORT =====")
print("Monthly Income: ₹", income)
print("Total Expenses: ₹", total_expenses)
print("Remaining Savings: ₹", savings)

if savings >= 0:
    print("Good job! You are within your budget.")
else:
    print("Warning! Your expenses exceed your income.")
