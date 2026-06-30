import datetime
import time

employee = {
    'Name': input('Name: '),
    'Birth year': int(input('Birth year: ')),
    'Work permit': int(input('Work permit (0 if none): '))
}

if employee['Work permit'] != 0:
    employee['Hiring year'] = int(input('Hiring year: '))
    employee['Salary'] = int(input('Salary: '))

    current_year = datetime.datetime.now().year
    current_age = current_year - employee['Birth year']

    employee['Retirement age'] = (
        current_age +
        (employee['Hiring year'] + 35 - current_year)
    )

print('=' * 40)

for key, value in employee.items():
    print(f'- {key}: {value}')
    time.sleep(1)
