# Create a function with keyword arguments

def student_information(name,age):
    
    print("Name of the Student:",name)
    print("Age:",age)

student_information('Palani',28)

# Assign a different name to function and call it through the new name
class A():
    def start(self):
        return print("Hello,Welcome to Python" )

obj=A()
obj.start()

def Ans():
    def B():
        print("Hi")
    return B

x = Ans()
x()   # Hi



