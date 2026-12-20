# TECHNOVA SOLUTIONS
# EMPLOYEE PAYROLL MANAGEMENT SYSTEM

# 1. PARENT CLASS
class Employee:

    def __init__(self, emp_id, name, email, phone,
                 joining_date, department):

        self.emp_id = emp_id
        self.name = name
        self.email = email
        self.phone = phone
        self.joining_date = joining_date
        self.department = department

    def calculate_salary(self):
        pass

    def display_details(self):

        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)
        print("Joining Date:", self.joining_date)
        print("Department:", self.department)

# 2. FULL-TIME EMPLOYEE
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, email, phone,
                 joining_date, department,
                 basic_salary, bonus):

        super().__init__(
            emp_id, name, email, phone,
            joining_date, department
        )

        self.basic_salary = basic_salary
        self.bonus = bonus

    def calculate_salary(self):

        return self.basic_salary + self.bonus

    def display_details(self):

        super().display_details()

        print("Employee Type: Full-Time")
        print("Basic Salary:", self.basic_salary)
        print("Monthly Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())

# 3. PART-TIME EMPLOYEE
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, email, phone,
                 joining_date, department,
                 hourly_rate, hours_worked):

        super().__init__(
            emp_id, name, email, phone,
            joining_date, department
        )

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked

    def display_details(self):

        super().display_details()

        print("Employee Type: Part-Time")
        print("Hourly Rate:", self.hourly_rate)
        print("Working Hours:", self.hours_worked)
        print("Total Salary:", self.calculate_salary())

# 4. SALES EMPLOYEE
class SalesEmployee(Employee):

    def __init__(self, emp_id, name, email, phone,
                 joining_date, department,
                 basic_salary, total_sales, commission_rate):

        super().__init__(
            emp_id, name, email, phone,
            joining_date, department
        )

        self.basic_salary = basic_salary
        self.total_sales = total_sales
        self.commission_rate = commission_rate

    def calculate_salary(self):

        commission = (self.total_sales * self.commission_rate) / 100

        return self.basic_salary + commission

    def display_details(self):

        super().display_details()

        commission = (self.total_sales * self.commission_rate) / 100

        print("Employee Type: Sales")
        print("Basic Salary:", self.basic_salary)
        print("Total Sales:", self.total_sales)
        print("Commission Rate:", self.commission_rate, "%")
        print("Commission Earned:", commission)
        print("Total Salary:", self.calculate_salary())

# 5. PAYROLL SYSTEM
class PayrollSystem:

    def __init__(self):

        self.employees = []

    def add_employee(self, employee):

        self.employees.append(employee)

    def display_employees(self):

        print("\n========== EMPLOYEE DETAILS ==========")

        for employee in self.employees:

            employee.display_details()
            print("-" * 40)

    def generate_payroll(self):

        print("\n========== MONTHLY PAYROLL REPORT ==========")

        total_payroll = 0

        for employee in self.employees:

            salary = employee.calculate_salary()

            total_payroll += salary

            print(
                "Employee:", employee.name,
                "| ID:", employee.emp_id,
                "| Salary: Rs.", salary
            )

        print("-" * 50)

        print("Total Company Payroll: Rs.", total_payroll)

# 6. CREATING EMPLOYEE OBJECTS
employee1 = FullTimeEmployee(
    101, "Ali", "ali@gmail.com", "03001234567",
    "01-01-2025", "Information Technology",
    100000, 20000
)

employee2 = PartTimeEmployee(
    102, "Sara", "sara@gmail.com", "03011234567",
    "15-02-2025", "Marketing",
    500, 80
)

employee3 = SalesEmployee(
    103, "Ahmed", "ahmed@gmail.com", "03021234567",
    "10-03-2025", "Sales",
    50000, 500000, 5
)

# 7. RUNNING THE PAYROLL SYSTEM
payroll = PayrollSystem()

payroll.add_employee(employee1)
payroll.add_employee(employee2)
payroll.add_employee(employee3)

payroll.display_employees()

payroll.generate_payroll()
