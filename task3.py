eded1 = float(input("Birinci ədədi daxil edin: "))
eded2 = float(input("İkinci ədədi daxil edin: "))
emeliyyat = input("Əməliyyatı daxil edin (+, -, *, /): ")

if emeliyyat == '+':
    netice = eded1 + eded2
elif emeliyyat == '-':
    netice = eded1 - eded2
elif emeliyyat == '*':
    netice = eded1 * eded2
elif emeliyyat == '/':
    if eded2 != 0:
        netice = eded1 / eded2
    else:
        netice = "Sıfıra bölmək olmaz!"
else:
    netice = "Yanlış əməliyyat daxil etdiniz!"

print("Nəticə:", netice)
