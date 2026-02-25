# Exercise 1: Perform Basic Set Operations
a={1,2,3.4,6.9,'Siva','Palani',3,2,1}
print(a)

# Exercise 2: Union of Sets
set1={'Palani',2,4.5,9,11,True} 
set2={2,4.5,9,11,'Palani',False,23}
uno_set=set1|set2
print(uno_set)

# Exercise 3: Intersection of Sets
set1={'Palani',2,4.5,9,11,True} 
set2={2,4.5,9,11,'Palani',False,23}
intersect_set=set1&set2
print(intersect_set)

# Exercise 4: Difference of Sets
set1={'Palani',2,4.5,9,11,True} 
set2={2,4.5,9,11,'Palani',False,23}
difference_set=set1-set2
print(difference_set)

# Exercise 5: Symmetric Difference
set1={'Palani',2,4.5,9,11,True} 
set2={2,4.5,9,11,'Palani',False,23}
syst=set1.symmetric_difference(set2)
print(syst)

# Exercise 6: Add a list of Elements to a Set
set3={2,3,5.8,'Raghul'}
list1=[2,3,'Palani','Ravi',34,9.7]
for element in list1:
    print(element)
set3.update(list1)
print(set3)


# Exercise 7: Set Difference Update

x={1,2,3,4}
y={5,9,2,1}
x.difference_update(y)
print(x)
print(y)

# Exercise 8: Remove Items From Set Simultaneously
x={1,2,3,4}
y={5,9,2,1}
x.discard(y)
print(x)

# Exercise 9: Check Subset
seta={1,2,5,8}
setb={3,2,10,11}
is_subset=seta.issubset(setb)
print(is_subset)

# Exercise 10: Check Superset