units=int(input("Enter value"))
bill=0
if units<=100:
    print("No Charge")
elif units<=200:
      bill =units*5
else:
     bill=units*10
     print("Electricity Bill is:",bill)
   