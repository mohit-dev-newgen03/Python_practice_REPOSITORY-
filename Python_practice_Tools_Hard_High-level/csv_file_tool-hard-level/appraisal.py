import csv

employees_data_list = []

with open("employees.csv", "r", encoding="utf-8", newline="") as employees_data:
    employees_reader = csv.DictReader(employees_data) 
    
    for employee in employees_reader:
        employees_data_list.append(employee)


def cleaning_fake_employees():
    valid_departments = ("backend", "frontend", "devops", "qa")
    cleaned_employees = []

    for employee in employees_data_list:    
        department = employee["department"]

        try:
            employee_salary = float(employee["salary"])
            employee_rating = float(employee["rating"])
        except ValueError:
            continue

        if employee_salary <= 0 or employee_rating <= 0:
            continue

        if department.lower() not in valid_departments:
            continue

        cleaned_employees.append(employee)


    return cleaned_employees


def employees_appraisal_fnc(employees_list):
    appraised_employees_list = []

    for employee_row in employees_list: 
        name = employee_row["name"]
        department = employee_row["department"]
        total_rating = float(employee_row["rating"])
        current_salary = float(employee_row["salary"])
        
        if total_rating >= 4.0 and current_salary <= 100000:
            bonus_amount = current_salary * 0.10
            new_salary = current_salary + bonus_amount

            approved_employee_dict = {"name" : name, "department" : department}
            approved_employee_dict.update({"bonus" : bonus_amount, "salary" : new_salary})
            appraised_employees_list.append(approved_employee_dict)
        else:
            continue

    headers = ["name", "department", "bonus", "salary"]
    with open("bonus_payout.csv", mode="w", encoding="utf-8", newline="") as appraised_file:
        appraised_writer = csv.DictWriter(appraised_file, fieldnames=headers)
        appraised_writer.writeheader()
        appraised_writer.writerows(appraised_employees_list)


if __name__ == "__main__":
    employees_appraisal_fnc(cleaning_fake_employees())