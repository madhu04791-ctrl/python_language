n=int(input("Enter a number:"))
total=0
for i in range(1,n+1):
    total = total + i**3
print("The sum of cubes is:",total)