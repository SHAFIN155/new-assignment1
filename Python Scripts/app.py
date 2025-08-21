year = int(input("enter the year: "))
if (year % 400== 0)or (year % 4==0)and(year % 100 != 0):
    print(f"it is leap year")
else:
    print(f"no leap year")






