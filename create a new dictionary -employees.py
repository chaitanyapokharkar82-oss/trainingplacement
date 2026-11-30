employees = {
    "emp_id": 101,
    "emp_name": "Aarav",
    "emp_dept": "Engineering",
    "emp_salary": 75000,
    "emp_exp": 3,  # years of exp
}


employees["emp_joinDt"] = 2025

print(employees["emp_dept"])

for key in employees:
  print(key)


for value in employees.values():
  print(value)

