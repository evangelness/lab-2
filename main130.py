price = 2700
n = int(input('Enter a number of price: '))

if n >= 10 and n <= 19:
    discount = 10
elif n >= 19 and n <= 49:
    discount = 20
elif n >= 49 and n <= 99:
    discount = 30
elif n >= 100:
    discount = 40
else:
    discount = 0

total = n * price * (1 - discount / 100)

print(f'The amount of discount is {discount}%,total amount of the purchase after the discount is UAH {total}.')