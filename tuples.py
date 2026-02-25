# Exercise 1: Perform Basic Tuple Operations
letters=('a','b','c','d','e','f')
print(letters[1])
print(letters[3])
print(letters[1:4])
# Exercise 2: Tuple Repetition

t=(2,3,4)
print(t*4)
# Exercise 3: Slicing Tuples

print(letters[-1])
print(letters[-3])
print(letters[2])
# Exercise 4: Reverse the tuple
print(letters[::-1])
print(letters[::-2])
# Exercise 5: Access Nested Tuples
num=(23,45.9,90,7,(20,45,89,81),(8,1.6,9,2.50))
#.    0  1   2. 3  4            5
print(num[5][1])
# Exercise 6: Create a tuple with single item 50

t1=(75,)
my_tuple=('TK',)
print(t1)
print(my_tuple)
# Exercise 7: Unpack the tuple into 4 variables
colors=('Black','Orange','Green')
print(colors)
a,b,c=colors
print(a)
print(b)
print(c)
# Exercise 8: Swap two tuples in Python
t1=(2,5,'Palani',True)
t3=('P',78.9,5,12.90)
t1,t3=t3,t1
print(t1)
print(t3)
# Exercise 9: Copy Specific Elements From Tuple
students=('Anu','Ajay','Rajesh',9.8,97.08,True)
new_copy=students[1:4]
new_copy1=students[-1]
print(new_copy)
print(new_copy1)
# Exercise 10: List to Tuple
list_elements=[1,2,3,4,5]
a=tuple(list_elements)
print(a)