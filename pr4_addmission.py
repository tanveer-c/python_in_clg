marks=int(input("enter the marks:"))
age=int(input("enter the age:"))
if marks>50:
    if age>18:
        print("you are eligible for admission")
    else:
        print("you are not eligible for admission")

else:
    print("marks are less than 50")