n=int(input("enter a number: "))
sum=0
if n<=0:
    print("pls enter a valid number")
else:
    for i in range(1,n):
        if n%i==0:
            sum+=i
    if sum==n:
        print("PERFECT")
    else:
        print("NOT PERFECT")