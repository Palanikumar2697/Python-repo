# Create a list of 5 numbers and print it.

list=[2,5,8,10,11]
print(list)

# Find the sum and average of elements in a list.

a=[2,9,12,21,56]

sum_of=sum(a)
average=sum_of/len(a)
print(sum_of)
print(average)

# Find the largest and smallest number in a list.

b=[2,7,80,7.5,100,190]

largest=max(b)
smallest=min(b)

print(largest)
print(smallest)

# Count how many times a given element appears in a list.

a1=[1,2,8,9,2,8,9,11,13,15,21]
num=21
count=a1.count(num)
print(count)

# Reverse a list without using reverse().
a1.sort()
print(a1)

# Check whether a number exists in a list.

for num in b:
   if num==90:
     print("is existed")
     break
   else:
      print("is not existed")
      break


# Remove duplicate elements from a list.

# Sort a list in ascending and descending order.

# Create a new list containing only even numbers.

# Copy one list into another.