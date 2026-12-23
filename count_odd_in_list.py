numbers=list(map(int,input("Enetr the numbers:").split()))
count=0
for i in numbers:
    if i%2==1:
        count+=1
print("The count of odd number is :",count)