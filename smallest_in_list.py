numbers=list(map(int,input("Enter the numbers:").split()))
smallest=numbers[0]
for i in numbers:
    if i<smallest:
        smallest = i
print("The smallest number is:",smallest)