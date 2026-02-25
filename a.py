class A:
    def __init__(self, name, age,designation):
        self.name = name
        self.age = age
        self.designation=designation

    def display(self):
        print("Name of the Candidate:", self.name)
        print("Your Age is:", self.age)
        print("Current Designation:",self.designation)
        print("-------------------------------------")


candidates = []
n = int(input("How many candidates? "))
# Get input
for i in range(n):
    name = input("Enter your Name: ")
    age = int(input("Enter your Age: "))
    designation=input("Enter designation:")
    candidates.append(A(name, age, designation))

# Print all candidates at once
print("\n***********************")
print("\nAll Candidate Details:")
print("\n***********************")
for candidate in candidates:
    candidate.display()


