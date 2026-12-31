from datetime import date
Categories = ("Food", "Travel", "Fun", "other")
expenses = []
Category_Count = {}
spent = {}
budget = 800
def add_expense(item, amount , category):
    "Add date to each record"
    if amount<=0:
        raise ValueError("Please enter a positive amount")
    spent[category] = spent.get(category , 0) + amount
    expense = {"item": item, "amount": amount, "category": category, "date": date.today()}
    expenses.append(expense)
def show_category(category):
    """print the expenses in one catgeory"""
    picked = [expense for expense in expenses if expense["category"] == category]
    word = "expense" if len(picked) == 1 else "expenses"
    print(f"---{category}: {len(picked)}-{word}---")
    for expense in picked:
        print(f"{expense['item']:<10}Rs{expense['amount']:.2f}")
if __name__ == "__main__":
    add_expense("chai", 20, "Food")
    show_category("Food")