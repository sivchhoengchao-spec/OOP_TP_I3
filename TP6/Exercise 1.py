class Employee:

    def __init__ (self,name,position,salary):

        self.__name = name
        self.__position = position
        self.__salary = salary

    def get_name(self):
        return self.__name
    
    def get_position(self):
        return self.__position

    def get_salary(self):
        if self.__salary > 0:
            return self.__salary
        else:
            print("Salary must be greater than 0")
            return None 

    def set_salary(self,new_salary):
        
        if new_salary > 0:

            self.__salary = new_salary
        else:
            print("Salary must be greater than 0")

    def display_info(self):
        return (f"Name: {self.__name}\n"
                 f"Position: {self.__position}\n"
                 f"Salary: {self.__salary}$")

    def __str__(self):
        return (f"Name: {self.__name}\n"
                 f"Position: {self.__position}\n"
                 f"Salary: {self.__salary}$")


employee1 = Employee("John Doe", "Manager", 50000)
employee2 = Employee("Jane Smith", "Developer", 60000)
employee3 = Employee("Mike Johnson", "Designer", 45000)

print("====================display_info==========================")
for employee in [employee1, employee2, employee3]:
    print(f"\n{employee.display_info()}")

print("==================   str   ============================")
for employee in [employee1, employee2, employee3]:
    print("\n",employee)


print("\n",employee1.get_name())
print(employee1.get_salary())