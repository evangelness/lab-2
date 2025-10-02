r = float(input("Введіть радіус: "))
n = int(input("Введіть номер послуги: "))

pi = 3.14
if n == 1:
    result = 2 * pi * r
elif n == 2:
    result = pi * r * r
elif n == 3:
    result = (4/3) * pi * (r ** 3)
elif n == 4:
    result = 4 * pi * (r ** 2)
else:
    result = None

if result is not None:
    print(f"{result:.2f}")
else:
    print("Немає такої послуги")
