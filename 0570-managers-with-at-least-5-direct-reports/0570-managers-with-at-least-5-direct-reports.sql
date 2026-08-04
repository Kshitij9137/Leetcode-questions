# Write your MySQL query statement below
select name from employee where Id in (
select managerId from Employee Group by managerId having count(managerId) >= 5)