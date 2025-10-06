# Step 6 – Delete Employee Function
def delete_employee():
    emp_id = input("Enter Employee ID to delete: ")
    for emp in employees:
        if emp["ID"] == emp_id:
            employees.remove(emp)
            print(f"Employee {emp['Name']} deleted successfully!")
            return
    print("Employee not found.")
