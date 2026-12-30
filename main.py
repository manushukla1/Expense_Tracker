# my expense tracker
Categories = ("Food", "Travel", "Fun", "other")
total = 0
expenses = []
Category_Count = {}
spent = {}
budget = 800
def average(amount):
    return total / len(expenses)
def get_rates (currency):
    """Return what 1 rupess is in that currency"""
    rates = {"USD" : 0.12, "EUR" : 0.01}
    return rates[currency]
def convert (amount, currency= "USD"):
    return amount * get_rates(currency)
def show_category(category):
    """print the expenses in one catgeory"""
    picked = [expense for expense in expenses if expense["category"] == category]
    word = "expense" if len(picked) == 1 else "expenses"
    print(f"---{category}: {len(picked)}-{word}---")
    for expense in picked:
        print(f"{expense['item']:<10}Rs{expense['amount']:.2f}")

while True:                       #for n in  range(3):
    item = input("Item:").strip().title()  # input always return Str --- chaining is happening
    if item == "Done":
        break
    if item == "":
        continue
    # item = item[0:3]
    amount = float(input("Amount:"))
    category = input("Category:").strip().title()
    if category not in Categories:
        category = "other"
    spent[category] = spent.get(category, 0) + amount
    total += amount
    expense = {"item":item, "amount":amount, "category":category}
    expenses.append(expense)
    print(f"{item[0:3]:<10}Rs{amount:.2f}   {category}")  #<10 make this at least 10 wide text on left, .2f means 2 decimal points
    if total >= budget:
        print("Over budget")
    elif total >= budget * 0.8:
        print("Close to Budget")
print("---Expenses---")
for expense in expenses:
    print(f"{expense['item']:<10}Rs{expense['amount']:.2f} {expense['category']}")
print(f"Total       Rs{total:.2f}")
print(f"In USD      ${convert(total):.2f}")
print(f"In EUR      ${convert(total,"EUR"):.2f}")
if expenses:
    biggest = max(expenses, key = lambda expense : expense["amount"])
    over_100 = [expense["category"] for expense in expenses if expense["amount"] > 100]
    print(over_100)
    print(f"Average     Rs{(total)/len(expenses):.2f} ")
    print(f"Biggest     Rs{biggest['amount']:.2f}  {biggest['item']}")

    print("---Top 3---")
    top = sorted(expenses, key = lambda expense : expense["amount"])[:3]
    for expense in top:
        print(f"{expense['item']:<10}Rs{expense['amount']:.2f}")
    # print("Categories Used:", ", ".join(sorted(used)))
    # print("Categories Unused:", ",".join(sorted(set(Categories) - used)))
    print("---By category---")
    for category , value  in spent.items():
        print(f"{category:<10}Rs{value:.2f}")
    print("---By category count---")
    for expense in expenses:
        category = expense['category']
        Category_Count[category] = Category_Count.get(category, 0) + 1
    print(Category_Count)
while True:
    show = input("Show category:").strip().title()
    if show == "Done":
        break
    show_category(show)
average_amount =  [ expense["amount"] for expense in expenses]
print(average(average_amount))
# picked = [expense for expense in expenses if expense["category"] == show]
# word = "Expense" if len(picked) == 1 else "Expenses"
# print(f"--- {show:<10}:{len(picked):<10} {word}---")
# for expense in picked:
#     print(f"{expense['item']:<10}Rs{expense['amount']:.2f}")
# only_food = {expense["item"]:expense["amount"] for expense in expenses if expense["category"] == "Food"}
# print(only_food)

