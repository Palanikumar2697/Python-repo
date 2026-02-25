# Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5,
#  between 2000 and 3200 (both included). The numbers obtained should be printed in a comma-separated sequence
#  on a single line.

result=[]
for i in range(2000,3200):
    if i %7==0 and i%5 !=0:
        result.append(str(i))
print(",".join(result))

# Write a program which can compute the factorial of a given numbers. 
# The results should be printed in a comma-separated sequence on a single line. 
# Suppose the following input is supplied to the program: 8 Then, the output should be: 40320

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

n = int(input("Enter a number: "))
print(factorial(n))

#With a given integral number n, write a program to generate a dictionary 
# that contains (i, i*i) such that is an integral number between 1 and n (both included). 
# and then the program should print the dictionary. Suppose the following input is supplied to
#  the program: 8 Then, the output should be: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}

n = int(input("Enter a number: "))
result = {}

for i in range(1, n + 1):
    result[i] = i * i

print(result)

# Write a program which accepts a sequence of comma-separated numbers from console and generate a 
# list and a tuple which contains every number. Suppose the following input is 
# supplied to the program: 34,67,55,33,12,98 Then, the output should be: ['34', '67', '55', '33', '12', '98'] ('34', '67', '55', '33', '12', '98')

values = input("Enter comma separated numbers: ").split(",")

lst = values
tup = tuple(values)

print("List:",lst)
print("Tuples:",tup)

#Define a class which has at least two methods: getString: to get a
#  string from console input printString: to print the string in upper case.
#  Also please include simple test function to test the class methods.

class Testmethod:
    def getString(self):
        self.text=input("Enter the String:")
    def printString(self):
        print(self.text.upper())
    def printString1(self):
        print(self.text.lower())

def test():
    obj=Testmethod()
    obj.getString()
    obj.printString()
    obj.printString1()
test()

# Write a program that accepts a comma separated sequence of words as input and
# prints the words in a comma-separated sequence after sorting them alphabetically. 
# Suppose the following input is supplied to the program:
# without,hello,bag,world Then, the output should be: bag,hello,without,world

words = input("Enter comma-separated words: ")
word_list = words.split(",")
word_list.sort()
print(",".join(word_list))

# Write a program that accepts a sequence of whitespace separated words
# as input and prints the words after removing all duplicate words and sorting
# them alphanumerically. Suppose the following input is supplied to the program: 
# hello world and practice makes perfect and hello world again Then, the output should be:
# again and hello makes perfect practice world

words = input("Enter words: ")
word_list = words.split()
unique_words = sorted(set(word_list))
print(" ".join(unique_words))

# Write a program, which will find all such numbers between 1000 and 3000 (both included) 
# such that each digit of the number is an even number.
# The numbers obtained should be printed in a comma-separated sequence on a single line.
result = []

for num in range(1000, 3001):
    if all(int(digit) % 2 == 0 for digit in str(num)):
        result.append(str(num))

print(",".join(result))

# Write a program that accepts a sentence and calculate the number of letters and digits. Suppose
# the following input is supplied to the program: hello world! 123 Then, the output should be: 
# LETTERS 10 DIGITS 3
sentence = input("Enter a sentence: ")

letters = 0
digits = 0

for char in sentence:
    if char.isalpha():
        letters += 1
    elif char.isdigit():
        digits += 1

print("LETTERS", letters)
print("DIGITS", digits)

#  Write a program that accepts a sentence and calculate the number of upper case
# letters and lower case letters. Suppose the following input is supplied to the program:
# Hello world! Then, the output should be: UPPER CASE 1 LOWER CASE 9

sentence = input("Enter a sentence: ")

upper = 0
lower = 0

for char in sentence:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1

print("UPPER CASE", upper)
print("LOWER CASE", lower)
