height = float(input("enter height in meters: "))
weight = float(input("enter weight in kg: "))
bmi = weight/ (height ** 2)
print("bmi:", round(bmi, 2))
if bmi < 18.5:
    print("under weight")
elif 18.5<= bmi <= 24.9:
    print("normal")
elif 25<= bmi <= 29.9:
    print("over weight")
else:
    print("obese")