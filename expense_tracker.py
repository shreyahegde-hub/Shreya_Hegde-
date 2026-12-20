print("===== EXPENSE TRACKER =====")
budget = float(input("Enter monthly budget: ₹"))
food = float(input("Food expenses: ₹"))
travel = float(input("Travel expenses: ₹"))
shopping = float(input("Shopping expenses: ₹"))
other = float(input("Other expenses: ₹"))
total = food + travel + shopping + other
remaining = budget - total
print("\n===== MONTHLY REPORT =====")
print("Total expenses: ₹", total)
print("Remaining money: ₹", remaining)
if remaining >= 0:
    print("You are within your budget!")
else:
    print("You have exceeded your budget!")
