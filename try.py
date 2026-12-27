# # # sum = 0
# # # for n in range(1,101):
# # #     sum += n
# # #     print(sum)
# # # print(f"Sum:{sum}")
# #
# #
# # print(list(range(5)))
# # print(list("Chai"))
# #
# # prices = [150, 20 ,500 , 200]
# #
# # print(prices[1:3])
# # print(prices[:2])
# # print(prices[2:])
# # print(prices[-2:])
# # print(prices[::2])
# # print(prices[::-1])
# # print(prices)
# #
# #
# # print(150 in prices)
# # print(2 in prices)
# # print(2 not in prices)
# #
# # print(prices.index(150))
# # print(prices.count(150 ))
#
# # amounts = [150,20,500,200]
# #
# # amounts= amounts[-3:]
# #
# #
# # print(f"Average:  {sum(amounts)/len(amounts):.2f}")
#
#  #Enemurate -------------
#
# names = ["Lunch", "Movies","Groceries"]
#
# # n = 1
# #  for name in names:
# #      print(n , name )
# #      n +=1
#
# for n , name in enumerate(names , start=1): # if start is not set then it will start from 0
#     print(n , name)


# zip() function()

names = ["Lunch", "Movies","Groceries"]
amounts = [150,500]

for name , amount in zip(names , amounts):
    print(name , amount)