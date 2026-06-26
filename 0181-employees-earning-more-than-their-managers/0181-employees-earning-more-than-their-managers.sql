SELECT 
    emp.name AS Employee
FROM 
    Employee AS emp, 
    Employee AS mng
WHERE 
    emp.managerId = mng.id 
    AND emp.salary > mng.salary;
