def faktorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * faktorial(n-1)

eded = int(input("Faktorialını hesablamaq istədiyiniz ədədi daxil edin: "))
if eded < 0:
    print("Mənfi ədədin faktorialı olmaz.")
else:
    print(f"{eded}! =", faktorial(eded))
