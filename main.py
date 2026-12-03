# Run with: python main.py

from expense import Expense
from budget import Budget
from debt import Debt
import database as db

def show_menu():
    print("\n===== EXPENSE TRACKER + DENI TRACKER =====")
    print("1. List All Expenses")
    print("2. Add Expense")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Set Monthly Budget")
    print("6. Check Budget")
    print("7. Summary")
    print("8. Add Debt / Deni")
    print("9. List Debts + Mark as Paid")
    print("0. Exit")
    print("==============================")

def list_expenses():
    rows = db.get_expenses()
    if not rows:
        print("No expenses yet!")
        return
    print(f"\n{'ID':<4} {'Title':<15} {'Category':<12} {'Amount':<10} {'Date':<12} {'Note'}")
    print("-" * 70)
    for r in rows:
        # r = (id, title, category, amount, date, note)
        print(f"{r[0]:<4} {r[1]:<15} {r[2]:<12} {r[3]:<10} {r[4]:<12} {r[5]}")

def add_expense():
    print("\n--- Add Expense ---")
    title = input("Title (e.g. Lunch): ")
    print("Categories: Food, Transport, Airtime, Rent, Data, Other")
    category = input("Category: ")
    try:
        amount = float(input("Amount (KSh): "))
    except:
        print(" Amount must be a number!")
        return
    date = input("Date (YYYY-MM-DD) e.g. 2026-12-03: ")
    note = input("Note (optional): ")
# This creates expense object and validates it before adding to database
    expense = Expense(id=None, title=title, category=category, amount=amount, date=date, note=note)
    valid, msg = expense.is_valid()
    if valid:
        db.add_expense(expense)
        print(f" Added! {title} - {category} - KSh {amount}")
        if expense.is_big_expense():
            print(" This is a BIG expense (>= KSh 1000)!")
        # Check budget
        month = date[:7] # "2026-12-03" outputs as "2026-12"
        spent = db.get_total_by_month(month)
        budget_obj = db.get_budget(month) # Returns a Budget object!
        if budget_obj.budget_limit > 0:
            print(f"Budget {month}: Spent KSh {spent} / Budget KSh {budget_obj.budget_limit} - {budget_obj.get_status(spent)}")
            if budget_obj.is_over_budget(spent):
                print(f"Now OVER BUDGET! Over by KSh {abs(budget_obj.get_remaining(spent))}")
    else:
        print(f"{msg}")

def update_expense():
    list_expenses()
    try:
        exp_id = int(input("\nEnter ID to update: "))
    except:
        print("ID must be a number!")
        return
    title = input("New Title: ")
    category = input("New Category: ")
    try:
        amount = float(input("New Amount: "))
    except:
        print("Amount must be a number!")
        return
    date = input("New Date (YYYY-MM-DD): ")
    note = input("New Note: ")
    expense = Expense(id=exp_id, title=title, category=category, amount=amount, date=date, note=note)
    valid, msg = expense.is_valid()
    if valid:
        db.update_expense(expense)
        print("Updated!")
    else:
        print(f"{msg}")

def delete_expense():
    list_expenses()
    try:
        exp_id = int(input("\nEnter ID to delete: "))
        db.delete_expense(exp_id)
        print("Deleted!")
    except:
        print("Invalid ID!")

def set_budget():
    print("\n--- Set Monthly Budget ---")
    month = input("Budget Month (YYYY-MM) e.g. 2026-12: ")
    try:
        amount = float(input("Overall Monthly Budget (KSh): "))
    except:
        print("Budget amount must be a number!")
        return
    budget_obj = Budget(month=month, budget_limit=amount)
    valid, msg = budget_obj.is_valid()
    if valid:
        db.add_budget(budget_obj) # Pass OBJECT, not numbers!
        print(f"Budget for {month} set to KSh {amount}!")
    else:
        print(f"{msg}")

def check_budget():
    print("\n--- Check Budget ---")
    month = input("Check Month (YYYY-MM) e.g. 2026-12: ")
    budget_obj = db.get_budget(month)
    spent = db.get_total_by_month(month)
    budget = budget_obj.budget_limit
    remaining = budget_obj.get_remaining(spent)
    status = budget_obj.get_status(spent) if budget > 0 else "NO BUDGET"
    
    print(f"\n--- Budget for {month} ---")
    print(f"Budget: KSh {budget_obj.budget_limit}")
    print(f"Spent: KSh {spent}")
    print(f"Remaining: KSh {remaining}")
    print(f"Used: {budget_obj.get_percentage_used(spent):.1f}%")
    print(f"Status: {status}")
    
    if budget_obj.budget_limit == 0:
        print("No budget set for this month yet! Go to Option 5.")
    elif budget_obj.is_over_budget(spent):
        print(f"OVER BUDGET! You spent KSh {abs(budget_obj.get_remaining(spent))} more!")
    else:
        print(f"WITHIN BUDGET! You have KSh {budget_obj.get_remaining(spent)} left!")

def summary():
    rows = db.get_expenses()
    if not rows:
        print("No data yet!")
        return
    total = sum(r[3] for r in rows)
    avg = total / len(rows)
    print(f"\nTotal Spent: KSh {total}")
    print(f"Average: KSh {avg:.0f}")
    print(f"Count: {len(rows)}")
    print("\n--- Per Category ---")
    cats = {}
    for r in rows:
        cats[r[2]] = cats.get(r[2], 0) + r[3]
    for cat, tot in cats.items():
        print(f"{cat}: KSh {tot}")
    print("\n--- Per Month ---")
    for month, tot, count in db.get_monthly_summary():
        # Show budget status per month using Budget class!
        budget_obj = db.get_budget(month)
        status = budget_obj.get_status(tot) if budget_obj.budget_limit > 0 else "NO BUDGET"
        print(f"{month}: KSh {tot} ({count} expenses) - Budget KSh {budget_obj.budget_limit} - {status}")
        
def add_debt_menu():
    print("\n--- Add Debt / Deni ---")
    person = input("Person name (e.g. Brian): ")
    print("Type: 1 = I OWE them, 2 = THEY OWE me")
    choice = input("Choose 1 or 2: ")
    debt_type = "I OWE" if choice == "1" else "THEY OWE"
    try:
        amount = float(input("Amount (KSh): "))
    except:
        print("Amount must be a number!")
        return
    date_input = input("Date (YYYY-MM-DD): ")
    note = input("Note (e.g. For lunch): ")

    debt = Debt(person=person, amount=amount, type=debt_type, date=date_input, note=note)
    valid, msg = debt.is_valid()
    if valid:
        db.add_debt(debt)
        print(f"Saved! {debt_type} {person} KSh {amount}")
    else:
        print(f"{msg}")

def list_debts_menu():
    rows = db.get_debts()
    if not rows:
        print("No debts! You are free!")
        return
    print(f"\n{'ID':<4} {'Person':<12} {'Amount':<10} {'Type':<10} {'Date':<12} {'Status':<10} {'Note'}")
    print("-" * 80)
    for r in rows:
        # r = (id, person, amount, type, date, is_paid, note)
        status = "PAID" if r[5] == 1 else "UNPAID"
        print(f"{r[0]:<4} {r[1]:<12} {r[2]:<10} {r[3]:<10} {r[4]:<12} {status:<10} {r[6]}")

    # Shows the Summary
    i_owe, they_owe = db.get_debt_summary()
    print(f"\nYou still OWE people: KSh {i_owe}")
    print(f"People still OWE you: KSh {they_owe}")
    print(f"Net: KSh {they_owe - i_owe} (Positive = Good for you!)")

    # Mark as paid
    try:
        pay_id = input("\nEnter ID to mark as PAID (or press Enter to skip): ")
        if pay_id.strip() != "":
            db.mark_debt_paid(int(pay_id))
            print("Marked as PAID! Deni cleared!")
    except:
        print("Invalid ID!")


# --- MAIN LOOP ---
if __name__ == "__main__":
    db.create_tables()
    while True:
        show_menu()
        choice = input("Choose (0-9): ")
        if choice == "1":
            list_expenses()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            check_budget()
        elif choice == "7":
            summary()
        elif choice == "8":
            add_debt_menu()
        elif choice == "9":
            list_debts_menu()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice! Try 0-9.")