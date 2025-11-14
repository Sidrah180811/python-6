height= float(input("Enter your height in metres"))
weight= float(input("Enter your weight in killgrams"))

BMI = weight/height**2
print(BMI)

if BMI<=19:
    print("you are underweight")
elif BMI<=25:
    print("you are healhy")
elif BMI<=30:
    print("overweight")
elif BMI<=35:
    print("you are severely overweight")
elif BMI<=40:
    print("you are obese")
else:
    print("you are severely obese")