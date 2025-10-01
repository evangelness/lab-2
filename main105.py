letter1 = input("Введіть першу літеру: ")
letter2 = input("Введіть другу літеру: ")

if letter1 < letter2:
    print(f"{letter1} is less than {letter2}")
elif letter1 > letter2:
    print(f"{letter1} is not less than {letter2}")