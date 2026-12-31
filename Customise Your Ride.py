print("Welcome to Travel.com")
g=str(input("Gender?- Male or Female"))
if g=="Female":
   g="Ma'am"
else: g="Sir"
print("Please select a favourable transport-", g)
print("Note: Please mention the vehicle in the same format as the ones given below")
print("Car,Bike,Train")
Vehicle=(input("Write the name of the vehicle"))
if Vehicle=="Car":
    print("Passenger Limit-7")
    a=int(input("Input the no. of passengers"))
    if a>=7:
      print("Seats Unavailable, Book Again")
    else:print("Preparing your ride. Thankyou for booking",g)
elif Vehicle=="Bike":
    print("Passenger Limit-1")
    b=int(input("Input the no. of passengers"))
    if b>=1:
      print("Seats Unavailable, Book Again")
    else:print("Preparing your ride. Thankyou for booking",g)
elif Vehicle=="Train":
    print("Passenger Limit-6")
    c=int(input("Input the no. of passengers"))
    if c>=6:
      print("Seats Unavailable, Book Again")
    else:print("Preparing your ride. Thankyou for booking",g)
else:print("Invalid Vehicle Selection/Vehicle Not Available")




