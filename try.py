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
# # names = ["Lunch", "Movies","Groceries"]
# #
# # # n = 1
# # #  for name in names:
# # #      print(n , name )
# # #      n +=1
# #
# # for n , name in enumerate(names , start=1): # if start is not set then it will start from 0
# #     print(n , name)
#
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
# print(items)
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


this_month = {"food", "travel","Fun"}

last_month = {"food","gifts"}

print(sorted(this_month | last_month))
print(sorted(this_month & last_month))
print(sorted(this_month - last_month))
print(sorted(last_month - this_month))