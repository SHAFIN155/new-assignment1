a = int(input("enter the value of a: "))
b = int(input("enter the value of b:  "))
c = int(input("enter the value of c:  "))
if(a>b) and (a>c):
    print(f"the largest number is{a}")
elif(b>a)and (b>c):
    print(f"the largest number is{b}")
else:
    print(f"the largest number is{c}")