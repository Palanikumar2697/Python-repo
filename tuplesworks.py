my_tuple=(2,4,6,8)
fruits=('Apple','Pineapple','Orange','Banana',45.6,79,100)
a=('w',)

print(my_tuple)
print(fruits)
print(a)

# Accessing Tuple Elements (Indexing)

print(fruits[1])
print(my_tuple[:-1])

for f in fruits:
    print(fruits)

# Tuple Operations
t1=(2,4,6,8)
t2=(5,6,9,10)
t3=t1+t2
print(t3)
rep=t1*3
print(t1*3)
print(rep)

emp=('Arjun',23,'QA tester')

name,age,designation=emp
print(name)
print(age)
print(designation)

list=[2,5,7,9,11]
print(list)
tuples=tuple(list)
print(tuples)