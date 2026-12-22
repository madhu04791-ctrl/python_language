n=int(input("Enter a number:"))
total = 0
for i in range(1,n+1):
    if i%2==1:
        total=total+i
print("The sum of odd number is:",total)