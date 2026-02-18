# ps1b.py
# Assignment 1 - Part B
# Saving with a Raise
# Collaborators: (Write names if any)

# Inputs
annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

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
    # Monthly investment return
    current_savings += current_savings * (annual_return / 12)

    # Monthly savings
    current_savings += monthly_salary * portion_saved

    months += 1

    # Apply raise every 6 months
    if months % 6 == 0:
        annual_salary += annual_salary * semi_annual_raise
        monthly_salary = annual_salary / 12

# Output
print("Number of months:", months)
