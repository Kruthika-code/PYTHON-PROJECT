"""
Mini-Project: Expense & Budget Tracker
Calculates total expenses, remaining budget, and categorizes spending status.
"""
budget = float(input("Enter your monthly budget: "))
total_spent = 0.0
items = []

print("Type 'done' as the item name when you finish.")

while True:
    name = input("Item name (or 'done'): ").strip()
    if name.lower() == "done":
        break

    cost = float(input("Cost for " + name + ": "))
    items.append((name, cost))
    total_spent = total_spent + cost

print("\n--- Summary ---")
for name, cost in items:
    print(name, ":", cost)

print("Budget:", budget)
print("Total Spent:", total_spent)

if total_spent <= budget:
    remaining = budget - total_spent
    print("Remaining:", remaining)
else:
    extra = total_spent - budget
    print("Over budget by:", extra)
