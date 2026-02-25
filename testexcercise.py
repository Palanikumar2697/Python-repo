# 1. Write a Python function to find the maximum of three numbers.
def maximum_num(a,b,c):
   print("Maximum:",max(a,b,c))

def mininum_num(a,b,c):
   print("Minimum:",min(a,b,c))
   
maximum_num(2,5,9)
mininum_num(4,7,1)
    
# 2. Write a Python function to sum all the numbers in a list.
def sum_of_list(numbers):
    listsum = sum(numbers)
    return listsum

print(sum_of_list([2, 4, 6, 10, 12, 14]))

# 3. Write a Python function to multiply all the numbers in a list.
def multiply_list(numbers):
    multiply = 5
    for n in numbers:
        multiply *= n
    return multiply

print(multiply_list([2, 4, 6, 10,12]))

# 4. Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
        return fact


n=0
print("Factorial of", n, "is:", factorial(n))

# 5. Write a Python program to print the even numbers from a given list.
def print_even_numbers(num):
    for n in num:
        if n % 2 == 0:
            print("Even Numbers present in list:",n)
def print_odd_numbers(num):
    for n in num:
        if n % 2 != 0:
            print("Odd Numbers present in list:",n)

print_even_numbers([1, 2, 3, 4, 5, 6, 7, 8])
print_odd_numbers([2,5,6,12,15])