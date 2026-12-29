# my expense tracker
Categories = ("Food", "Travel", "Fun", "other")
total = 0
expenses = []
Category_Count = {}
spent = {}
budget = 800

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
if expenses:
    print(f"Average     Rs{(total)/len(expenses):.2f} ")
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


