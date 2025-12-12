import mysql.connector

# -------------------------------
# MySQL Connection
# -------------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",   # your MySQL password
    database="payroll_db"
)

cursor = conn.cursor()

# -------------------------------
# Add Employee
# -------------------------------
def add_employee():
    name = input("Enter employee name: ")
    basic = float(input("Enter basic salary: "))

    hra = basic * 0.20     # 20%
    da = basic * 0.10      # 10%
    total = basic + hra + da

    sql = "INSERT INTO employees(name, basic_salary, hra, da, total_salary) VALUES (%s, %s, %s, %s, %s)"
    data = (name, basic, hra, da, total)

    cursor.execute(sql, data)
    conn.commit()
    print("Employee added successfully!\n")


# -------------------------------
# Display All Employees
# -------------------------------
def display_employees():
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    print("\n------ Employee Details ------")
    for row in rows:
        print("ID:", row[0], "| Name:", row[1], "| Basic:", row[2], "| HRA:", row[3], "| DA:", row[4], "| Total:", row[5])
    print("--------------------------------\n")


# -------------------------------
# Update Salary
# -------------------------------
def update_salary():
    emp_id = int(input("Enter employee ID to update salary: "))
    new_basic = float(input("Enter new basic salary: "))

    hra = new_basic * 0.20
    da = new_basic * 0.10
    total = new_basic + hra + da

    sql = "UPDATE employees SET basic_salary=%s, hra=%s, da=%s, total_salary=%s WHERE id=%s"
    data = (new_basic, hra, da, total, emp_id)

    cursor.execute(sql, data)
    conn.commit()
    print("Salary updated successfully!\n")


# -------------------------------
# Delete Employee
# -------------------------------
def delete_employee():
    emp_id = int(input("Enter employee ID to delete: "))

    cursor.execute("DELETE FROM employees WHERE id=%s", (emp_id,))
    conn.commit()
    print("Employee deleted successfully!\n")


# -------------------------------
# Menu Driven Program
# -------------------------------
while True:
    print("""
========= Employee Payroll System =========
1. Add Employee
2. Display All Employees
3. Update Salary
4. Delete Employee
5. Exit
""")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_employee()
    elif choice == 2:
        display_employees()
    elif choice == 3:
        update_salary()
    elif choice == 4:
        delete_employee()
    elif choice == 5:
        print("Exiting Program...")
        break
    else:
        print("Invalid choice! Try again.\n")
