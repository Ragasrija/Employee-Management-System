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
                  