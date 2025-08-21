a = float(input("enter a value: "))
b = float(input("enter a value: "))
c = float(input("enter a value: "))
if (a+b>c)and(a+c>b)and(c+b>a):
    print(f"it is a triangle")
else:
    print(f"it is not a triangle")