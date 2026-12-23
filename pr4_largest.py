a=int(input("enter the number"))
b=int(input("enter the number"))
c=int(input("enter the number"))
if a>b and a>c:
    print("the largest number is ",a)
elif b>a and b>c:
    print("the largest number is ",b)
elif c>b and c>a:
    print("the largest number is ",c)