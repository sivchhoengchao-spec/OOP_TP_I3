
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)
        print(f"{employee.name} added to {self.department_name}")

    def remove_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                self.employees.remove(employee)
                print(f"{employee.name} removed successfully!")
                return

        print("Employee not found!")

    def calculate_total_salary(self):
        total = 0
        for employee in self.employees:
            total += employee.salary

        return total

    def find_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        return None

    def show_employees(self):
        print(f"\nDepartment: {self.department_name}")

        if len(self.employees) == 0:
            print("No employees in this department.")
        else:
            for employee in self.employees:
                print(f"ID: {employee.employee_id}")
                print(f"Name: {employee.name}")
                print(f"Salary: ${employee.salary}")
                print("----------------------")

        print(f"Total Salary: ${self.calculate_total_salary()}")


class Company:
    def __init__(self, company_name):
        self.company_name = company_name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)
        print(f"{department.department_name} added to {self.company_name}")

    def show_departments(self):
        print(f"\n========== {self.company_name} ==========")

        for department in self.departments:
            department.show_employees()


emp1 = Employee("E001", "Chao", 1000)
emp2 = Employee("E002", "Dara", 1200)
emp3 = Employee("E003", "Sok", 1500)

emp4 = Employee("E004", "David", 2000)
emp5 = Employee("E005", "John", 1800)

it_department = Department("IT Department")
hr_department = Department("HR Department")

it_department.add_employee(emp1)
it_department.add_employee(emp2)
it_department.add_employee(emp3)

hr_department.add_employee(emp4)
hr_department.add_employee(emp5)

company = Company("ABC Company")

company.add_department(it_department)
company.add_department(hr_department)

company.show_departments()

found = it_department.find_employee("E002")

if found is not None:
    print(f"\nFound Employee: {found.name}")
else:
    print("\nEmployee not found!")

it_department.remove_employee("E001")

company.show_departments()

