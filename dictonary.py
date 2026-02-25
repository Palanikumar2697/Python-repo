# Exercise 1: Perform basic dictionary operations
emp={"name":"Arun", "age":25}
print(emp)
print(emp["name"])
print(emp["age"])

emp["name"]='Ravi'
emp["age"]=27

print(emp)

# Exercise 2: Perform dictionary operations

# Exercise 3: Convert Dictionary from Lists

list1=["name","age","subject"]
list2=["Arjun",25,"Java"]

convert={list1:list2 for list1,list2 in zip(list1,list2)}
print(convert)





# Exercise 4: Clear Dictionary
emp.clear();
print(emp)
# Exercise 5: Merge two Python dictionaries into one

emp1={"numbers":1,"name":"Palani"}
emp2={"place":"nagl","rollno":101}

merge={**emp1,**emp2}
print(merge)

# Exercise 6: Count Character Frequencies
# Exercise 7: Access Nested Dictionary
sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict["class"]["student"])
print(sampleDict["class"]["student"]["marks"])

print(sampleDict["class"]["student"]["marks"]["physics"])

# Exercise 8: Print the value of key ‘history’ from nested dict

print(sampleDict["class"]["student"]["marks"]["history"])

# Exercise 9: Modify Nested Dictionary

sampleDict["class"]["student"]["marks"]["name"]="Pazhani"
print(sampleDict)

# Exercise 10: Initialize dictionary with default values
Students=["Siva","Rajesh"]
defaults_students={"age":25,"designation":"Software Tester"}
result= dict.fromkeys(Students,defaults_students)
print(result)
print(defaults_students)