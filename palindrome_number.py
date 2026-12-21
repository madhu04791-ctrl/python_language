x=int(input("Enter the number : "))
a=x%10
b=(x//10)%10
c=x//100
Palindrome = (a*100)+(b*10)+c
if Palindrome == x:
    print("The number is palindrome")
else:
    print("The number is not palindrome" )