n = int(input("Введіть вартість у копійках: "))

hrn = n // 100 #гривня
kop = n % 100 #копійка

if kop == 0:
    print(f"{hrn}")
else:
    print(f"{hrn} {kop}")