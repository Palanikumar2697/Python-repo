import json
import os

FILE_NAME = "employees.json"

# Load employees from file
def load_employees():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save employees to file
def save_employees(employees):
    with open(FILE_NAME, "w") as file:
        json.dump(employees, file, indent=4)

# Check duplicate Employee ID
def is_duplicate_id(employees, emp_id):
    for emp in employees:
        if emp["Employee ID"] == emp_id:
            return True
    return False

# Add employee
def add_employee(employees):
    try:
        n = int(input("How many employees do you want to enter? "))
    except ValueError:
        print("❌ Please enter a valid number!")
        return

    for i in range(1, n + 1):
        print(f"\nEnter details for Employee {i}")

        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("❌ Employee ID must be a number! Skipping...")
            continue

        if is_duplicate_id(employees, emp_id):
            print("❌ Employee ID already exists! Skipping...")
            continue

        try:
            age = int(input("Enter Age: "))
        except ValueError:
            print("❌ Age must be a number! Skipping...")
            continue

        employee = {
            "Employee ID": emp_id,
            "Name": input("Enter Name: "),
            "Age": age,
            "Designation": input("Enter Designation: "),
            "Department": input("Enter Department: ")
        }

        employees.append(employee)
        print("✅ Employee added successfully!")

    save_employees(employees)


# Search employee by ID
def search_employee(employees):
    emp_id = int(input("Enter Employee ID to search: "))

    for emp in employees:
        if emp["Employee ID"] == emp_id:
            print("\n***** Employee Found *****")
            print("Employee ID:", emp["Employee ID"])
            print("Name:", emp["Name"])
            print("Age:", emp["Age"])
            print("Designation:", emp["Designation"])
            print("Department:", emp["Department"])
            return

    print("❌ Employee not found!")

# Display all employees
def display_employees(employees):
    if not employees:
        print("No employees found.")
        return

    print("\n******** ALL EMPLOYEES ********")
    for emp in employees:
        print("********************************")
        print("Employee ID:", emp["Employee ID"])
        print("Name:", emp["Name"])
        print("Age:", emp["Age"])
        print("Designation:", emp["Designation"])
        print("Department:", emp["Department"])
    print("********************************")
def update_employee(employees):
    try:
        emp_id = int(input("Enter Employee ID to update: "))
    except ValueError:
        print("❌ Invalid Employee ID!")
        return

    for emp in employees:
        if emp["Employee ID"] == emp_id:
            print("\n***** Employee Found *****")
            print("Leave blank to keep existing value\n")

            name = input(f"Name ({emp['Name']}): ")
            age = input(f"Age ({emp['Age']}): ")
            designation = input(f"Designation ({emp['Designation']}): ")
            department = input(f"Department ({emp['Department']}): ")

            if name:
                emp["Name"] = name
            if age:
                try:
                    emp["Age"] = int(age)
                except ValueError:
                    print("❌ Invalid age. Keeping old value.")
            if designation:
                emp["Designation"] = designation
            if department:
                emp["Department"] = department

            save_employees(employees)
            print("✅ Employee updated successfully!")
            return

    print("❌ Employee not found!")
def delete_employee(employees):
    try:
        emp_id = int(input("Enter Employee ID to delete: "))
    except ValueError:
        print("❌ Invalid Employee ID!")
        return

    for i, emp in enumerate(employees):
        if emp["Employee ID"] == emp_id:
            print("\n***** Employee Found *****")
            print("Name:", emp["Name"])
            print("Designation:", emp["Designation"])

            confirm = input("Are you sure you want to delete this employee? (y/n): ").lower()
            if confirm == "y":
                employees.pop(i)
                save_employees(employees)
                print("✅ Employee deleted successfully!")
            else:
                print("❌ Delete cancelled.")
            return

    print("❌ Employee not found!")


# Menu-driven program
def menu():
    employees = load_employees()

    while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. Search Employee by ID")
        print("3. Display All Employees")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            search_employee(employees)
        elif choice == "3":
            display_employees(employees)
        elif choice == "4":
            update_employee(employees)
        elif choice == "5":
            delete_employee(employees)
        elif choice == "6":
            save_employees(employees)
            print("👋 Exiting program. Data saved.")
            break
        else:
            print("❌ Invalid choice. Try again.")

menu()
