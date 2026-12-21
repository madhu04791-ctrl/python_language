x=int(input("Enter the number: "))
a=x%10
b=(x//10)%10
c=x//100
total = a+b+c
print("First digit: ", c)
print("second digit: ", b)
print("Third digit: ", a)
print("Sum of three digits: ", total)

