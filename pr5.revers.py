n=int(input("enter the number"))
a=0
rev=0
while n>0:
#for i in range(1,n+1):

    a=n%10
    rev = rev*10+a
    n//=10


print(rev)