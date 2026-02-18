# ps1a.py
# Assignment 1 - Part A
# House Hunting
# Collaborators: (Write names if any)

# Inputs
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

# Constants
portion_down_payment = 0.25
annual_return = 0.04

# Initial values
current_savings = 0
monthly_salary = annual_salary / 12
down_payment = total_cost * portion_down_payment
months = 0

# Loop until savings reach down payment
while current_savings < down_payment:
    # Add monthly investment return
    current_savings += current_savings * (annual_return / 12)

    # Add monthly savings
    current_savings += monthly_salary * portion_saved

    months += 1

# Output
print("Number of months:", months)
