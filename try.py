# # # # # # sum = 0
# # # # # # for n in range(1,101):
# # # # # #     sum += n
# # # # # #     print(sum)
# # # # # # print(f"Sum:{sum}")
# # # # #
# # # # #
# # # # # print(list(range(5)))
# # # # # print(list("Chai"))
# # # # #
# # # # # prices = [150, 20 ,500 , 200]
# # # # #
# # # # # print(prices[1:3])
# # # # # print(prices[:2])
# # # # # print(prices[2:])
# # # # # print(prices[-2:])
# # # # # print(prices[::2])
# # # # # print(prices[::-1])
# # # # # print(prices)
# # # # #
# # # # #
# # # # # print(150 in prices)
# # # # # print(2 in prices)
# # # # # print(2 not in prices)
# # # # #
# # # # # print(prices.index(150))
# # # # # print(prices.count(150 ))
# # # #
# # # # # amounts = [150,20,500,200]
# # # # #
# # # # # amounts= amounts[-3:]
# # # # #
# # # # #
# # # # # print(f"Average:  {sum(amounts)/len(amounts):.2f}")
# # # #
# # # #  #Enemurate -------------
# # # #
# # names = ["Lunch", "Movies","Groceries"]
# # # #
# # # # # n = 1
# # # # #  for name in names:
# # # # #      print(n , name )
# # # # #      n +=1
# # # #
# # # for n , name in enumerate(names , start=1): # if start is not set then it will start from 0
# # #     print(n , name)
# # # #
# # #
# # # # zip() function()
# # #
# # # names = ["Lunch", "Movies","Groceries"]
# # # amounts = [150,500]
# # #
# # # for name , amount in zip(names , amounts):
# # #     print(name , amount)
# #
# # #
# # # items = ["Lunch", "Movie", "Groceries", "Chai"]
# # # items.sort()
# # #  print(items)
# # # items = sorted(items)
# # # print(", ".join(items))
# #
# #
# # # pairs = [("Lunch", 150), ("Movie", 500), ("Chai", 20)]
# # # total = 0
# # # # Print every name with its amount, then the total.
# # # for pair in pairs:  for name , amount this would also work
# # #     Expense , amount = pair
# # #     total += amount
# # #     print(Expense, amount)
# # # print(total)
# #
# #
# # # this_month = {"food", "travel","Fun"}
# # #
# # # last_month = {"food","gifts"}
# # #
# # # print(sorted(this_month | last_month))
# # # print(sorted(this_month & last_month))
# # # print(sorted(this_month - last_month))
# # # print(sorted(last_month - this_month))
# #
# # # prices = [150,20,200]
# # #
# # # # with_fee = [price +10 for price in prices ] # list comprehension
# # #
# # # with_fee = [price for price in prices if price>100] # applied gate if condition check
# # # # for price in prices:
# # # #     with_fee.append(price +10)
# # # print(with_fee)
# # #
# # # expenses = [
# # #     {"item": "Lunch", "amount": 150, "category": "Food"},
# # #     {"item": "Movie", "amount": 500, "category": "Fun"},
# # #     {"item": "Groceries", "amount": 200, "category": "Food"},
# # # ]
# # #
# # # amount = [expense["amount"] for expense in expenses]
# # # print(amount, max(amount))
# # #
# # # filter = [expense["category"] for expense in expenses if expense["category"]== "Food"]
# # # print(filter)
# # #
# # # prices = [150,20,200]
# # #
# # # filter = ["Big" if price>100 else "small" for price in prices]
# # #
# # # menu = {"Lunch": 150, "Chai": 20, "Movie": 500}
# # #
# # # with_fee = {key: value + 10 for key, value in menu.items()}
# # # print(with_fee)
# #
# #
# # # functions
# # #
# # # budget = 800
# # # def is_over(spent):
# # #     return spent >budget
# # # print(is_over(850))
# # # def reset():
# # #     global budget   # use it rarely
# # #     budget = 0   # this will not touch the outside budget cause here it is named inside but if we do global budget
# # # reset()
# # # print(budget)
# #
# #
# # # def tax(price):
# # #     return price * 5/100
# # # def with_tax(price):
# # #     return price + tax(price)
# # # print(with_tax(100))
# #
# # # def total_of(*amounts):
# # #     print(amounts)
# # #     return sum(amounts)
# # # print(total_of(150,20,500))
# # # def make_expense(**fields):
# # #     return fields
# # # print(make_expense(item = "Lunch", amount = 150))
# #
# # # def countdown(n):
# # #     if n == 0:
# # #         print("go!")
# # #         return
# # #     print(n)
# # #     countdown(n-1)
# # # countdown(3)
# #
# #
# # records = [
# #     {"item": "Lunch", "amount": 150},
# #     {"item": "Movie", "amount": 500},
# #     {"item": "Chai", "amount": 20},
# # ]
# #
# #
# # # # Function to extract amount from each dictionary
# # # def amount_of(expense):
# # #     return expense["amount"]
# #
# #
# # # Sort records based on amount (ascending order)
# # # for expense in sorted(records, key=amount_of):     ## always remember key is for sorting bro this is important key ke base pe hi sort hoga
# # #     print(expense["item"], expense["amount"])
# #
# # # for expense in sorted(records , key= lambda expense : expense["amount"], reverse = True)[:2]:  # keeping ony two sliced  first it will give amount then sorted and reversed then sliced
# # #     print(expense["item"],expense["amount"])
# #
# # # # biggest = max(records, key = lambda expense : expense["amount"])
# # # # print(biggest)
# # # print(min(records, key = lambda expense : expense["amount"]))
# #
# # #
# # # records = [
# # #     {"item": "Lunch", "amount": 150, "category": "Food"},
# # #     {"item": "Movie", "amount": 500, "category": "Fun"},
# # #     {"item": "Chai", "amount": 20, "category": "Food"},
# # #     {"item": "Groceries", "amount": 200, "category": "Food"},
# # # ]
# # #
# # # # for expense in sorted(records, key=lambda expense: (expense["category"], -expense["amount"])):
# # # #     print(expense["category"], expense["item"])
# # # #     print
# # #
# # # from datetime import date
# # #
# # # today = date.today()
# # #
# # # print(today.year, today.month, today.day)
# # # print(today.strftime("%d %m %Y"))
# # # print(today.strftime("%A, %B %d, %Y"))
# #
# # import rates
# # print(rates.convert(500,"USD"))
# #
# #
# # print(__name__)
# # import rates
# # print(rates.__name__)
# #
# # if __name__ == "__main__":
# # #     print("hi")
# # def to_number(text):
# #     try:
# #         return float(text)
# #     except ValueError:
# #         return 0
# # print(to_number(input("Enter a number: ")))
#
# # def add(amount):
# #     if amount <= 0:
# #         raise ValueError ("Amount must be positive and greater than 0")  --- # stops the add right here - the program stops and error is raised
# #     print("Added", amount)
# # try:
# #      add(-5)
# #      print("After add")
# # except ValueError as error:   # except Exception as error - use this indeeeeeeeeeeeed
# #     print("Caught:", error)
#
# # from rates import convert
# # try :
# #     convert(100, "JPY")
# # except ValueError as error:
# # #     print(error)
# #
# # f = open("note.txt","w", encoding="utf-8")  #-------read file
# # f.write("Chai 20\n")
# # f.write("Lunch 150\n")
# # f.close()
#
# # f = open("note.txt", encoding="utf-8")
# # text = f.read()  -- line by line
# # print(text)
# # print(len(f.read()))   # --- 0 1st read all the way to the end the bookmark stays there 2nd red starts at the end - nothing left, open again - a new bookmark
# # f.close()
#
# # print(f.readlines())  # -- another way to read file
# #
# #
# # for line in f:
# #     print(line.strip())  #-- strip() to remove line break and sapce between two lines
# # f.close()
# # with open("note.txt", "a" , encoding="utf-8") as file:
# #     file.write("Auto 80\n")
# # with open("note.txt",  encoding="utf-8") as file:
# #     for line in file:
# # #         print(line.strip())
# # # print(file.closed)
# #
# # with open("data/note.txt", "w", encoding="utf-8") as file:  #-- first you have to make the directory folder if folder not present error will be shown
# #     file.write("Auto 80\n")
# # with open("data/note.txt", "r", encoding="utf-8") as file:
# #     for line in file:
# #         print(line.strip())
#
# f = open("note.txt", "w", encoding="utf-8")
# f.write("Chai 20\n")
# f.close()
#
# g =  open("note.txt", "r", encoding="utf-8")
# print(len(g.read())) #--- the output would be 0 why because the f is still not close and the write went to into waiting area buffer time has not been yet wrote onto the disk
# # f.close() #--- look at the f.close above - due to that the output would be 8 cause f is closed
# g.close()

