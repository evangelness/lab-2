day, month, year = map(int, input("Введіть дату : ").split())

days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    days_in_month[1] = 29

if day > 1:
    day -= 1
else:
    if month == 1 :
        day = 31
        month = 12
        year -= 1
    else:
        month -= 1
        day = days_in_month[month - 1]

print(f"{day}.{month}.{year}")