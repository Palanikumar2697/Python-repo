class A:
    def __init__(self, name, age, designation):
        self.name = name
        self.age = age
        self.designation = designation


candidates = []

n = int(input("How many candidates? "))

# Get input
for i in range(n):
    name = input("Enter your Name: ")
    age = int(input("Enter your Age: "))
    designation = input("Enter Designation: ")
    candidates.append(A(name, age, designation))


# Print table
print("\nAll Candidate Details")
print("-" * 55)
print(f"{'S.No':<5}{'Name':<20}{'Age':<8}{'Designation':<20}")
print("-" * 55)

for i, c in enumerate(candidates, start=1):
    print(f"{i:<5}{c.name:<20}{c.age:<8}{c.designation:<20}")

print("-" * 55)
