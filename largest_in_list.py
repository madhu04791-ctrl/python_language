numbers=list(map(int,input("Enter the numbers:").split()))
largest=numbers[0]
for i in numbers:
    if i>largest:
        largest=i
print("The largest number is:",largest)
