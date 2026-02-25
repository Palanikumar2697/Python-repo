add_lambda=lambda x,y:x+y
print(add_lambda(2,3))

sub_lambda=lambda x,y:x-y
print(sub_lambda(8,3))
print(sub_lambda(5,11))

# Write a Python program to sort a list of tuples using Lambda.

a_list=[(1,2),(2,3),(3,4),(5,7),(9,7)]

sorted_list=sorted(a_list,key=lambda x:x[0])
print(sorted_list)

sorted_list = sorted(a_list, key=lambda x: x[1], reverse=True)
print(sorted_list)


# Write a Python program to square and cube every number in a given list of integers using Lambda

numbers = [1, 2, 3, 4, 5]


square_cube = list(map(lambda x: (x, x**2, x**3), numbers))

print("Number, Square, Cube:")
for item in square_cube:
    print(item)

# Write a Python program to count the even and odd numbers in a given array of integers using Lambda.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

even_count = len(list(filter(lambda x: x % 2 == 0, numbers)))
odd_count = len(list(filter(lambda x: x % 2 != 0, numbers)))

print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)

# Write a Python program to add two given lists using map and lambda.

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7, 8]

result = list(map(lambda x, y: x + y, list1, list2))

print("Added list:", result)


# WAP Using a lambda function with the reduce function
from functools import reduce
num=[3200,20]
test_div=reduce(lambda x,y:x/y,num)
test_sub=reduce(lambda x,y:x-y,num)
test_mult=reduce(lambda x,y:x*y,num)
test_add=reduce(lambda x,y:x+y,num)
print(test_div)
print(test_add)
print(test_sub)
print(test_mult)

# WAP Using a lambda function with the map function
num=[2,9,13]
sqrt=list(map(lambda x:x**2,num))
print(sqrt)

num=[20,40,60]
cube=list(map(lambda x:x**3,num))
print(cube)

# WAP Using a lambda function in list comprehension

num=[1,2,3,4,5]
sqrt=[(lambda x:x**2)(x) for x in num]
print(sqrt)

# WAP Using lambda function for sorting
