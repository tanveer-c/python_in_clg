n=int(input("Enter the no. of rows:"))
for i in range(1,n+1):
    print("")
    for k in range(n+1,i,-1):
        print(end=" ")
    for j in range(1,i):

        print("*",end=" ")