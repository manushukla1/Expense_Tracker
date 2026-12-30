# # # # sum = 0
# # # # for n in range(1,101):
# # # #     sum += n
# # # #     print(sum)
# # # # print(f"Sum:{sum}")
# # #
# # #
# # # print(list(range(5)))
# # # print(list("Chai"))
# # #
# # # prices = [150, 20 ,500 , 200]
# # #
# # # print(prices[1:3])
# # # print(prices[:2])
# # # print(prices[2:])
# # # print(prices[-2:])
# # # print(prices[::2])
# # # print(prices[::-1])
# # # print(prices)
# # #
# # #
# # # print(150 in prices)
# # # print(2 in prices)
# # # print(2 not in prices)
# # #
# # # print(prices.index(150))
# # # print(prices.count(150 ))
# #
# # # amounts = [150,20,500,200]
# # #
# # # amounts= amounts[-3:]
# # #
# # #
# # # print(f"Average:  {sum(amounts)/len(amounts):.2f}")
# #
# #  #Enemurate -------------
# #
names = ["Lunch", "Movies","Groceries"]
# #
# # # n = 1
# # #  for name in names:
# # #      print(n , name )
# # #      n +=1
# #
# for n , name in enumerate(names , start=1): # if start is not set then it will start from 0
#     print(n , name)
# #
#
# # zip() function()
#
# names = ["Lunch", "Movies","Groceries"]
# amounts = [150,500]
#
# for name , amount in zip(names , amounts):
#     print(name , amount)

#
# items = ["Lunch", "Movie", "Groceries", "Chai"]
# items.sort()
#  print(items)
# items = sorted(items)
# print(", ".join(items))


# pairs = [("Lunch", 150), ("Movie", 500), ("Chai", 20)]
# total = 0
# # Print every name with its amount, then the total.
# for pair in pairs:  for name , amount this would also work
#     Expense , amount = pair
#     total += amount
#     print(Expense, amount)
# print(total)


# this_month = {"food", "travel","Fun"}
#
# last_month = {"food","gifts"}
#
# print(sorted(this_month | last_month))
# print(sorted(this_month & last_month))
# print(sorted(this_month - last_month))
# print(sorted(last_month - this_month))

# prices = [150,20,200]
#
# # with_fee = [price +10 for price in prices ] # list comprehension
#
# with_fee = [price for price in prices if price>100] # applied gate if condition check
# # for price in prices:
# #     with_fee.append(price +10)
# print(with_fee)
#
# expenses = [
#     {"item": "Lunch", "amount": 150, "category": "Food"},
#     {"item": "Movie", "amount": 500, "category": "Fun"},
#     {"item": "Groceries", "amount": 200, "category": "Food"},
# ]
#
# amount = [expense["amount"] for expense in expenses]
# print(amount, max(amount))
#
# filter = [expense["category"] for expense in expenses if expense["category"]== "Food"]
# print(filter)
#
# prices = [150,20,200]
#
# filter = ["Big" if price>100 else "small" for price in prices]
#
# menu = {"Lunch": 150, "Chai": 20, "Movie": 500}
#
# with_fee = {key: value + 10 for key, value in menu.items()}
# print(with_fee)


# functions
#
# budget = 800
# def is_over(spent):
#     return spent >budget
# print(is_over(850))
# def reset():
#     global budget   # use it rarely
#     budget = 0   # this will not touch the outside budget cause here it is named inside but if we do global budget
# reset()
# print(budget)


# def tax(price):
#     return price * 5/100
# def with_tax(price):
#     return price + tax(price)
# print(with_tax(100))

# def total_of(*amounts):
#     print(amounts)
#     return sum(amounts)
# print(total_of(150,20,500))
# def make_expense(**fields):
#     return fields
# print(make_expense(item = "Lunch", amount = 150))

def countdown(n):
    if n == 0:
        print("go!")
        return
    print(n)
    countdown(n-1)
countdown(3)