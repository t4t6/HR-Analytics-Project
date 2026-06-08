import pandas as pd 
employees = []

while True:
    name = input("Enter employee name (or 'exit' to finish): ")
    if name.lower() == 'exit':
        print("\nExiting the program.")
        print("\n=====Employee Salary Tracking=====")
        
        for employee in employees:
            print(f"Name:{employee['name']}")
            print(f"Department:{employee['department']}")
            print(f"Salary:{employee['salary']}")
            print(f"Category:{employee['category']}")
            print("" * 30)
            
        if len(employees) > 0:
            salary_list = [employee['salary'] for employee in employees]
            
            print("......Statistics......")
            print(f"Total Employees: {len(employees)}")
            print(f"Average Salary: {sum(salary_list) / len(salary_list):.2f}")
            print(f"Highest Salary: {max(salary_list)}")
            print(f"Lowest Salary: {min(salary_list)}")
        break
    department = input("Enter employee department: ")
    try:
        salary = float(input("Enter employee salary: "))
    except ValueError:  
        print("Invalid salary input. Please enter a numeric value.")
        continue
    if salary < 30000:
        category = 'Low'
    elif 30000 <= salary < 70000:
        category = 'Medium'
    else: 
        category = 'High'
    employee = {
        'name': name,
        'department': department,
        'salary': salary,
        'category': category
    }
    employees.append(employee)  
    print(f"\nEmployee {name} added successfully.\n")

df = pd.DataFrame(employees)
df.to_excel('employee_salary_data.xlsx', index=False)
print("\nEmployee data saved to 'employee_salary_data.xlsx'.")

if not df.empty:
    print("\nEmployee Salary Data:")
    print(f"Total Employees: {len(df)}")
    print(f"Average Salary: {df['salary'].mean():.2f}")
    print(f"Highest Salary: {df['salary'].max()}")
    print(f"Lowest Salary: {df['salary'].min()}")