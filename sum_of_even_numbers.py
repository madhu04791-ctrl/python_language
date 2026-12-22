n=int(input("Enter the number:"))
total=0
for i in range(1,1+n):
    if i%2==0:
        total=total+i
print("The sum of even is :",total)       
