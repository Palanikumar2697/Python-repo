#WAP to define a method for printing even numbers from a range
def even_odd_range(n):
    print("Even Numbers:")
    for i in range(1,n+1):
        if i%2==0:
            print(i,end=" ")
    print("\nOdd Numbers:")
    for i in range(1,n+1):
        if i%2!=0:
            print(i,end=" ")
even_odd_range(10)