# my expense tracker

total = 20
item = input("Item:").strip().title()# input always return Str --- chaining is happening

# item = item[0:3]

amount = float(input("Amount:"))
total = total + amount
print(f"{item[0:3]:<10}Rs{amount:.2f}")  #<10 make this at least 10 wide text on left, .2f means 2 decimal points
print(f"Total     Rs{total:.2f}")

# An object of str class is string
# In string the numbers starts from 0 because the numbers are not the count but is the distance from the start till end
# item[0] = indexing
# print(item[0], item[-1])
# print(len(item))

budget = 800
if total >= budget:
    print("Over budget")
elif total >= budget * 0.8:
    print("Close to Budget")
else:
    print("Within Budget")
