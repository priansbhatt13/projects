# PR. 5 - OOP Wrapper
# Employee Management System


# 1. PERSON CLASS
class Person:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# 2. EMPLOYEE CLASS
class Employee(Person):
    def __init__(self, name="", age=0, employee_id="", salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = salary

    # Getter and setter for employee ID
    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    # Getter and setter for salary
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            print("Salary cannot be negative.")

    def display(self):
        print("\nEmployee Details:")
        super().display()
        print("Employee ID:", self.__employee_id)
        print("Salary: $", self.__salary)

    def __del__(self):
        # No external resources need to be released in this project.
        pass


# 3. MANAGER CLASS
class Manager(Employee):
    def __init__(self, name="", age=0, employee_id="",
                 salary=0, department=""):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    # Method overriding
    def display(self):
        print("\nManager Details:")
        super().display()
        print("Department:", self.department)


# 4. DEVELOPER CLASS
class Developer(Employee):
    def __init__(self, name="", age=0, employee_id="",
                 salary=0, programming_language=""):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    # Method overriding
    def display(self):
        print("\nDeveloper Details:")
        super().display()
        print("Programming Language:", self.programming_language)


# Employee records are stored temporarily while the program runs.
employees = {}


# 5. CREATE A PERSON
def create_person():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))

    person = Person(name, age)

    print("\nPerson created successfully!")
    person.display()


# 6. CREATE AN EMPLOYEE
def create_employee():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")

    if employee_id in employees:
        print("This Employee ID already exists!")
        return

    salary = float(input("Enter Salary: "))
    if salary < 0:
        print("Salary cannot be negative.")
        return

    employee = Employee(name, age, employee_id, salary)
    employees[employee_id] = employee

    print("\nEmployee created successfully!")
    employee.display()


# 7. CREATE A MANAGER
def create_manager():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")

    if employee_id in employees:
        print("This Employee ID already exists!")
        return

    salary = float(input("Enter Salary: "))
    if salary < 0:
        print("Salary cannot be negative.")
        return

    department = input("Enter Department: ")

    manager = Manager(name, age, employee_id, salary, department)
    employees[employee_id] = manager

    print("\nManager created successfully!")
    manager.display()


# 8. CREATE A DEVELOPER
def create_developer():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    employee_id = input("Enter Employee ID: ")

    if employee_id in employees:
        print("This Employee ID already exists!")
        return

    salary = float(input("Enter Salary: "))
    if salary < 0:
        print("Salary cannot be negative.")
        return

    language = input("Enter Programming Language: ")

    developer = Developer(name, age, employee_id, salary, language)
    employees[employee_id] = developer

    print("\nDeveloper created successfully!")
    developer.display()


# 9. SHOW EMPLOYEE DETAILS
def show_details():
    if not employees:
        print("\nNo employee records found.")
        return

    employee_id = input("Enter Employee ID: ")

    if employee_id in employees:
        employees[employee_id].display()
    else:
        print("Employee not found!")


# 10. UPDATE EMPLOYEE DETAILS
def update_employee():
    employee_id = input("Enter Employee ID to update: ")

    if employee_id not in employees:
        print("Employee not found!")
        return

    employee = employees[employee_id]

    print("\n1. Update Salary")
    print("2. Update Employee ID")
    choice = input("Enter your choice: ")

    if choice == "1":
        salary = float(input("Enter New Salary: "))
        employee.set_salary(salary)

        if salary >= 0:
            print("Salary updated successfully!")

    elif choice == "2":
        new_id = input("Enter New Employee ID: ")

        if new_id in employees:
            print("This Employee ID already exists!")
        elif new_id == "":
            print("Employee ID cannot be empty!")
        else:
            employee.set_employee_id(new_id)
            employees[new_id] = employee
            del employees[employee_id]
            print("Employee ID updated successfully!")

    else:
        print("Invalid choice!")


# 11. REMOVE EMPLOYEE
def remove_employee():
    employee_id = input("Enter Employee ID to remove: ")

    if employee_id in employees:
        del employees[employee_id]
        print("Employee removed successfully!")
    else:
        print("Employee not found!")


# 12. MAIN MENU
def main():
    print("======================================")
    print(" PYTHON OOP PROJECT")
    print(" EMPLOYEE MANAGEMENT SYSTEM")
    print("======================================")

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Show Details")
        print("5. Exit")
        print("6. Create a Developer")
        print("7. Update Employee")
        print("8. Remove Employee")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            create_person()
        elif choice == "2":
            create_employee()
        elif choice == "3":
            create_manager()
        elif choice == "4":
            show_details()
        elif choice == "5":
            print("\nExiting the system. All records will be cleared.")
            print("Goodbye!")
            break
        elif choice == "6":
            create_developer()
        elif choice == "7":
            update_employee()
        elif choice == "8":
            remove_employee()
        else:
            print("Invalid choice! Please try again.")


# 13. CHECK INHERITANCE
if __name__ == "__main__":
    main()

    print("\nInheritance Checking:")
    print("Is Manager a subclass of Employee?",
          issubclass(Manager, Employee))
    print("Is Developer a subclass of Employee?",
          issubclass(Developer, Employee))
    print("Is Employee a subclass of Person?",
          issubclass(Employee, Person))
