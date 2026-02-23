import { EmployeeType } from './Employee.js';

export const employees: EmployeeType[] = [
    {
        id: 1,
        name: "John Doe",
        position: "Software Engineer",
        salary: 75000,
        email: "john.doe@company.com",
        department: "Engineering",
        hireDate: new Date("2024-01-15"),
        isActive: true,
        age: 30
    },
    {
        id: 2,
        name: "Jane Smith",
        position: "Product Manager",
        salary: 85000,
        email: "jane.smith@company.com",
        department: "Product",
        hireDate: new Date("2023-06-20"),
        isActive: true,
        age: 35
    },
    {
        id: 3,
        name: "Bob Johnson",
        position: "Designer",
        salary: 70000,
        email: "bob.johnson@company.com",
        department: "Design",
        hireDate: new Date("2023-11-10"),
        isActive: false,
        age: 28
    }
];

function findEmployeeByName(name: string): EmployeeType | undefined {
    return employees.find(emp => emp.name === name);
}

function findEmployeesBySalaryRange(minSalary: number, maxSalary: number): EmployeeType[] {
    return employees.filter(emp => emp.salary >= minSalary && emp.salary <= maxSalary);
}

function findEmployeesAboveSalary(minSalary: number): EmployeeType[] {
    return employees.filter(emp => emp.salary > minSalary);
}

function findEmployeesAboveAge(minAge: number): EmployeeType[] {
    return employees.filter(emp => emp.age > minAge);
}

function getAllEmployeeNames(): string[] {
    return employees.map(emp => emp.name);
}

function getMaxSalary(): number {
    return Math.max(...employees.map(emp => emp.salary));
}

function getMaxSalaryWithReduce(): number {
    return employees.reduce((max, emp) => emp.salary > max ? emp.salary : max, 0);
}

function getAverageSalary() {
    return employees.reduce((sum, emp) => sum + emp.salary, 0) / employees.length;
}
export { findEmployeeByName, findEmployeesBySalaryRange, findEmployeesAboveSalary, findEmployeesAboveAge, getAllEmployeeNames, getMaxSalary, getMaxSalaryWithReduce, getAverageSalary };

