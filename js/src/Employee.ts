export type EmployeeType = {
    id: number;
    name: string;
    position: string;
    salary: number;
    email: `${string}@${string}.${string}`;
    department: string;
    hireDate: Date;
    isActive: boolean;
    age: number;
};

export const employee: EmployeeType = {
    id: 1,
    name: "John Doe",
    position: "Software Engineer",
    salary: 75000,
    email: "john.doe@company.com",
    department: "Engineering",
    hireDate: new Date("2024-01-15"),
    isActive: true,
    age: 30
};
