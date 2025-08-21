password=5778
attempts=0
while attempts<3:
    num=int(input("enter the num: "))
    if num==password:
        print("pass accepted")
        break
    else:
        attempts+=1
        print("wrong pass")
if attempts==3:
    print("account locked")
