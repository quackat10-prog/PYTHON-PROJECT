Units=float(input("Enter units consumed"))
if Units<=50 :
    Bill= Units*2.6+25
elif Units>50 and Units<100 :
    Bill= Units*3.25+35
elif Units>100 and Units<200 :
    Bill= Units*5.26+45
else: 
    Bill= Units*8.45+75
print("Bill", Bill)
    

