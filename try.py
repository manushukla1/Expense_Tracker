# sum = 0
# for n in range(1,101):
#     sum += n
#     print(sum)
# print(f"Sum:{sum}")


print(list(range(5)))
print(list("Chai"))

prices = [150, 20 ,500 , 200]

print(prices[1:3])
print(prices[:2])
print(prices[2:])
print(prices[-2:])
print(prices[::2])
print(prices[::-1])
print(prices)


print(150 in prices)
print(2 in prices)
print(2 not in prices)

print(prices.index(150))
print(prices.count(150 ))