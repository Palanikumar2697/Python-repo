
#WAP to define a method for printing -10 to -1
def print_negative_numbers():
    for i in range(-10,0):
        print(i, end=" ")
print_negative_numbers()

# WAP to define a method  for printing reverse number
def reverse_num(a):
    rev=0
    while a>0:
        rev=rev*10+(a%10)
        a=a//10
    print("Reverse number:",rev)
    
reverse_num(2345)