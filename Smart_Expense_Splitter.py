"""
Question (Problem Statement):
Smart Expense Splitter (Debt Simplifier)
Write a Python program that helps a group of friends settle shared expenses
with the minimum number of transactions:
- Accept entries in the format 'Name Amount' (e.g., 'Alice 120').
- Accumulate totals if the same person pays more than once.
- When the user types 'settle', compute total spent, equal share, net balances,
  and the minimized list of 'Debtor pays Creditor: Amount' transactions.
- Keep running for new groups until the user types 'exit' to quit.
"""


def simplify_debts(expenses):
    if len(expenses) < 2:
        return 0, 0, {}, []

    total_spent = sum(expenses.values())
    equal_share = total_spent / len(expenses)

    # Calculate net balance for each person
    balances = {
        person: round(paid - equal_share, 2)
        for person, paid in expenses.items()
    }

    creditors = []
    debtors = []
    for person, balance in balances.items():
        if balance > 0.01:
            creditors.append([person, balance])
        elif balance < -0.01:
            debtors.append([person, -balance])

    # Sort largest first to minimize the number of transactions
    creditors.sort(key=lambda x: x[1], reverse=True)
    debtors.sort(key=lambda x: x[1], reverse=True)

    transactions = []
    i = 0  # debtor index
    j = 0  # creditor index

    while i < len(debtors) and j < len(creditors):
        debtor_name, owed = debtors[i]
        creditor_name, credit = creditors[j]

        settled = round(min(owed, credit), 2)
        transactions.append(f"{debtor_name} pays {creditor_name}: {settled:.2f}")

        debtors[i][1] = round(owed - settled, 2)
        creditors[j][1] = round(credit - settled, 2)

        if debtors[i][1] < 0.01:
            i += 1
        if creditors[j][1] < 0.01:
            j += 1

    return total_spent, equal_share, balances, transactions


def main():
    print("=== Smart Expense Splitter ===")
    print("Enter 'Name Amount' (e.g., Alice 120).")
    print("Type 'settle' to calculate, or 'exit' to quit.\n")

    expenses = {}

    while True:
        user_input = input("Entry > ").strip()

        if user_input.lower() == "exit":
            print("Exiting Smart Expense Splitter. Goodbye!")
            break

        if user_input.lower() == "settle":
            if len(expenses) < 2:
                print("Please enter at least 2 people before settling.\n")
                continue

            total, share, balances, txns = simplify_debts(expenses)

            print("\n--- Settlement Summary ---")
            print(f"Total Spent : {total:.2f}")
            print(f"Equal Share : {share:.2f} per person")
            print("\nNet Balances:")
            for person, bal in balances.items():
                sign = "+" if bal >= 0 else ""
                print(f"  {person}: {sign}{bal:.2f}")

            print("\nMinimum Transactions:")
            if not txns:
                print("  Everyone is already settled!")
            else:
                for t in txns:
                    print(f"  - {t}")
            print("--------------------------\n")

            expenses.clear()
            print("Ready for a new group! (or type 'exit' to quit)")
            continue

        parts = user_input.split()
        if len(parts) != 2:
            print("Invalid format! Use: Name Amount (e.g., Alice 120)\n")
            continue

        name, amount_str = parts
        name = name.capitalize()

        try:
            amount = float(amount_str)
            if amount < 0:
                print("Amount cannot be negative.\n")
                continue
            expenses[name] = expenses.get(name, 0.0) + amount
            print(f"Recorded: {name} total paid = {expenses[name]:.2f}")
        except ValueError:
            print("Invalid amount! Please enter a number.\n")


if __name__ == "__main__":
    main()
