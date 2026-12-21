x=int(input("Enter the number:"))
if x % 5 == 0 and x % 3 == 0:
    print("The number is divisable by both")
elif x % 5 == 0 or x % 3 == 0:
    print("only one is divisable")
else:
    print("The number can't divisable") 