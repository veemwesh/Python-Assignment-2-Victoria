"""
Task 8: Net Salary Calculator

This program captures employee details, calculates
gross pay, PAYE, NHIF, NSSF, total deductions,
and net pay.
"""

# a. Capture employee details
payroll_number = input("Enter Payroll Number: ")
employee_name = input("Enter Employee Name: ")
gender = input("Enter Gender: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary (Ksh): "))

# b. Allowances
house_allowance = 6500
medical_allowance = 5500

gross_pay = basic_salary + house_allowance + medical_allowance

# c. Calculate PAYE using gross pay brackets
if gross_pay <= 30000:
    paye = 0
elif gross_pay <= 50000:
    paye = gross_pay * 0.04
elif gross_pay <= 80000:
    paye = gross_pay * 0.05
else:
    paye = gross_pay * 0.06

# d. Calculate NHIF and NSSF
nhif = gross_pay * 0.02
nssf = basic_salary * 0.03

# e. Total deductions and net pay
total_deductions = paye + nhif + nssf
net_pay = gross_pay - total_deductions

# f. Display employee details and salary breakdown
print("\n" + "=" * 45)
print("        EMPLOYEE NET SALARY REPORT")
print("=" * 45)

print(f"Payroll Number : {payroll_number}")
print(f"Employee Name  : {employee_name}")
print(f"Gender         : {gender}")
print(f"Department     : {department}")

print("\n------ Salary Breakdown ------")
print(f"Basic Salary      : Ksh {basic_salary:.2f}")
print(f"House Allowance   : Ksh {house_allowance:.2f}")
print(f"Medical Allowance : Ksh {medical_allowance:.2f}")
print(f"Gross Pay         : Ksh {gross_pay:.2f}")

print("\n------ Deductions ------")
print(f"PAYE              : Ksh {paye:.2f}")
print(f"NHIF (2%)         : Ksh {nhif:.2f}")
print(f"NSSF (3%)         : Ksh {nssf:.2f}")
print(f"Total Deductions  : Ksh {total_deductions:.2f}")

print("\n-------------------------------")
print(f"Net Pay           : Ksh {net_pay:.2f}")
print("=" * 45)