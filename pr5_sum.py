n=int(input("Enter a number: "))
sum=0
i=0
while i<=n:
    sum=sum+i
    i=i+1

print(sum)


print("in for loop")
n=int(input("Enter a number: "))
sum=0
for i in range(1,n+1):
    sum=sum+i

print(sum)