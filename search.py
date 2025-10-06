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
