x=int(input("Enetr the base:"))
y=int(input("Enter the exponent:"))
result=1
for i in range(1,y+1):
    result = result*x
print("The result is: ",result)
