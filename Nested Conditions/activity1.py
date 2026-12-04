attendance=float(input("Enter your attendance percentage"))
if attendance>=75 :
    print("You are permitted to the examination")
else: 
    cause=input("Was it a medical cause (Y/N)")
    if cause=="Y" :
        print("You are permitted to the examination")
    else: print("You are not permitted")