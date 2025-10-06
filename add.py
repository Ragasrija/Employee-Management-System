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
