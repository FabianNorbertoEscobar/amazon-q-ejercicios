class Employee:
    def __init__(self, id, name, position, salary):
        self.id = id
        self.name = name
        self.position = position
        self.salary = salary

employees = [
    Employee(1, "Juan Pérez", "Developer", 75000),
    Employee(2, "María García", "Designer", 65000),
    Employee(3, "Carlos López", "Manager", 90000),
    Employee(4, "Ana Martínez", "Developer", 80000),
    Employee(5, "Luis Rodríguez", "Analyst", 70000)
]

def get_all_names():
    return [emp.name for emp in employees]

def get_max_salary():
    return max(emp.salary for emp in employees)

def get_employees_above_salary(min_salary):
    return [emp for emp in employees if emp.salary > min_salary]

if __name__ == "__main__":
    print("All names:", get_all_names())
    print("Max salary:", get_max_salary())
    print("Employees above 70000:", [(emp.name, emp.salary) for emp in get_employees_above_salary(70000)])
