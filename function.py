
# WAP to define a method for printing even and odd numbers
def even_odd(num):
    print("Even:")
    for n in num:
        if n % 2 == 0:
            print(n)

    print("Odd:")
    for n in num:
        if n % 2 != 0:
            print(n)

num = [1, 9, 12,28,3.5,21,31.7, 27]
even_odd(num)



