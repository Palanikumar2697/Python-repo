# Exercise 1: Perform Basic List Operations
numbers=[2,2.5,True,'Palani','C']

print(numbers[1])
print(numbers[-1])

numbers.append(60)
print(numbers)

numbers.remove('C')
print(numbers)
print(len(numbers))


# Exercise 2: Perform List Manipulation
items=['Bat','Apple','Cat','Banana',34,79.8,True]

items.insert(2,9.234)
print(items)

items[4]='Raghu'
print(items)
del[items[2]]
print(items)

# Exercise 3: Sum and average of all numbers in a list
num = [10, 27, 39, 40, 60]

total = sum(num)
average = total / len(num)

print("Sum:", total)
print("Average:", average)

# Exercise 4: Reverse a list
num.reverse();
print(num)
print(num[::-1])
# Exercise 5: Turn every item of a list into its square
square=[1,2,3,4,5]
sqrt=[]
for i in square:
    sqrt.append(i*i)
print(sqrt)

# Exercise 6: Find Maximum and Minimum
findminmax=[34,78,90,37,12]
print("Maximum:",max(findminmax))
print("Minimum",min(findminmax))

# Exercise 7: Count Occurrences

# Exercise 8: Sort a list of numbers

num.sort();
print(num)
# Exercise 9: Create a copy of a list
newlist=[7,9.8,'Fazil','AK']
print(newlist)
copylist=newlist

print(copylist)
# Exercise 10: Combine two lists

list1=['Apple','Orange','Grapes','Pineapple']
list2=['Peas','Carrot','Brinjal','Tomatoes']
combine=list1+list2
print(combine)
