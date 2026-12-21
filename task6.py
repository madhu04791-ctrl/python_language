x=int(input("Enter the number: "))
a=x%10
b=(x//10)%10
c=x//100
reverse = (a*100) + (b*10) + (c*1)
print("Reverse string: ",reverse)