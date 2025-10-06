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