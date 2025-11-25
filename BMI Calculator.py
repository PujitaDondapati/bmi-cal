h=float(input("Enter your height in cm: "))
w=float(input("Enter your weight in kg: "))
h=h/100
bmi=w/(h*h)
BMI='%.2f' % bmi
print(f"Your body mass index is: {BMI}")
if bmi>0:
    if bmi<=18.5:
        print("Underweight")
    elif 18.5 <=bmi<=25:
        print("Normal Weight")
    elif 25 <=bmi<=30:
        print("Overweight")
    else:
        print("Obesity")
else:
    print("Enter valid details")
