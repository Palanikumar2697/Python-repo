#List
#Creating a list
#-----------------
marks=[56,46,90,100,34.5,60.7,49.22,70]
empty_list=[]
students=['Ajay','Bala','Subash','Giri','Swathy']
numbers = [10, 20, 30, 40]
names = ["Arun", "Priya", "Ravi"]
mixed = [1, "Hello", 3.5, True]
fruits = ["apple", "banana", "cherry"]
#Print and find type which belong to
print(marks)
print(empty_list)
print(students)
print(numbers)
print(names)
print(mixed)
print(type(fruits))

#Accessing List Elements (Indexing)

print(marks[0])
print(marks[2])
print(mixed[-1])
print(fruits[-3])

#Changing List Items

numbers[2]=49
print(numbers)

students[1]=2
print(students)

print(len(marks))
print(len(fruits))

#Adding Elements

marks.append(34.7)
print(marks)

marks.insert(2,140)
print(marks)

fruits.insert(-1,'Pineapple')
print(fruits)

names.insert(1,'Aravind')
names.insert(3,'Ragiiv')

print(names)

#Removing Elements

marks.remove(34.5)
print(marks)

marks.pop(3)
print(marks)

fruits.clear()
print(fruits)

for i in marks:
    print(marks)
fruits1 = ["apple", "banana", "cherry"]
print(fruits1)
print(len(fruits1))

#List Slicing

num=[1,2,3,4,5,6,7]
print(num[:1])
print(num[1:4])
print(num[::3])
print(num[::-3])

#Sorting a List

num.sort()
print(num)

num.reverse()
print(num)

num.sort(reverse=True)
print(num)

#Copying a list
names = ["Arun", "Priya", "Ravi"]

new_copy=names.copy()

print(new_copy)

matrix=[
    [1,2,3],
    [3,6,7,9],
    [4,9,11,14],
    [9,6,12,15]   
        ]
print(matrix[2][3])