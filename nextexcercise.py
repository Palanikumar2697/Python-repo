
price=float(input("Enter value"))
if price>100000:
    tax=price*0.15

elif price>50000 and price<=100000:
    tax=price*0.10
else:
    tax=price*0.05
print("Total tax:",tax)