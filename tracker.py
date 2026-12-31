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
def save():
    """write every expense to the data file"""
    with open("data/expenses.txt", "w",encoding = "utf-8") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']} , {expense['date']}\n")
def load():
    """read the  saved expenses back, if there is any."""
    try:
        with open("data/expenses.txt",encoding = "utf-8") as file:
            for line in file:
                item , amount, category, day = line.strip().split(",")
                expenses.append({"item": item, "amount": float(amount), "category": category, "date": day})
    except FileNotFoundError:
        pass   # placeholder when the file is loaded first time we have empty list
    for expense in expenses:
        spent[expense["category"]] = spent.get(expense["category"], 0) + expense["amount"]
if __name__ == "__main__":
    add_expense("chai", 20, "Food")
    show_category("Food")