# main.py

# Step 1 – Create an empty list
employees = []

# Step 2 – Add Employee Function
def add_employee():
    if len(employees) >= 8:
        print("Cannot add more employees. Limit reached (8).")
        return
    
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    role = input("Enter Role: ")
    
    try:
        salary = float(input("Enter Salary: "))
    except ValueError:
        print("Invalid salary. Please enter a number.")
        return
    
    employee = {
        "ID": emp_id,
        "Name": name,
        "Department": department,
        "Role": role,
        "Salary": salary
    }
    
    employees.append(employee)
    print(f"Employee {name} added successfully!")

# Step 3 – View Employees Function
def view_employees():
    if not employees:
        print("No employees found.")
    else:
        print("\n===== Employee List =====")
        for emp in employees:
            print(f"ID: {emp['ID']}, Name: {emp['Name']}, "
                  f"Department: {emp['Department']}, Role: {emp['Role']}, "
                  f"Salary: {emp['Salary']}")

# Step 4 – Search Employee Function
def search_employee():
    key = input("Enter Employee ID or Name to search: ")
    for emp in employees:
        if emp["ID"] == key or emp["Name"].lower() == key.lower():
            print(f"Found Employee → ID: {emp['ID']}, Name: {emp['Name']}, "
                  f"Department: {emp['Department']}, Role: {emp['Role']}, "
                  f"Salary: {emp['Salary']}")
            return
    print("Employee not found.")

# Step 5 – Update Employee Function
def update_employee():
    emp_id = input("Enter Employee ID to update: ")
    for emp in employees:
        if emp["ID"] == emp_id:
            print("What do you want to update?")
            print("1. Department")
            print("2. Role")
            print("3. Salary")
            choice = input("Enter choice: ")
            
            if choice == "1":
                emp["Department"] = input("Enter new Department: ")
            elif choice == "2":
                emp["Role"] = input("Enter new Role: ")
            elif choice == "3":
                try:
                    emp["Salary"] = float(input("Enter new Salary: "))
                except ValueError:
                    print("Invalid salary. Update cancelled.")
                    return
            else:
                print("Invalid choice. Update cancelled.")
                return
            
            print("Employee updated successfully!")
            return
    print("Employee not found.")

# Step 6 – Delete Employee Function
def delete_employee():
    emp_id = input("Enter Employee ID to delete: ")
    for emp in employees:
        if emp["ID"] == emp_id:
            employees.remove(emp)
            print(f"Employee {emp['Name']} deleted successfully!")
            return
    print("Employee not found.")

# Step 7 – Menu Loop
def main():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")

# Step 8 – Run
if __name__ == "__main__":
    main()
