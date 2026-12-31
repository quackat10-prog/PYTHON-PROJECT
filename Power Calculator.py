#Power Calculator
print("POWER CALCULATOR")
a= int(input("Enter Number "))
b= int(input("Enter the no. of times you want the no. to be multiplied by itself "))
c=0
for i in range(1,a+1):
    c=i**b
print("The power is", c)
