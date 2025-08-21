num = int(input("enter the sequence: "))
a=0
b=1
for x in range(num):
    print(a,end="")
    a,b=b,a+b