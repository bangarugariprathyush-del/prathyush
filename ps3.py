# ps1c.py
# Assignment 1 - Part C
# Finding the Right Amount to Save using Bisection Search
# Collaborators: (Write names if any)

# Input
starting_salary = float(input("Enter the starting salary: "))

# Constants
total_cost = 1000000
portion_down_payment = 0.25
annual_return = 0.04
semi_annual_raise = 0.07
months = 36
down_payment = total_cost * portion_down_payment
tolerance = 100

# Bisection search bounds
low = 0
high = 10000
steps = 0
best_rate = None

# Check if impossible (save 100%)
current_savings = 0
annual_salary = starting_salary
monthly_salary = annual_salary / 12

for month in range(1, months + 1):
    current_savings += current_savings * (annual_return / 12)
    current_savings += monthly_salary  # saving 100%

    if month % 6 == 0:
        annual_salary += annual_salary * semi_annual_raise
        monthly_salary = annual_salary / 12

if current_savings < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    # Bisection search
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000

        current_savings = 0
        annual_salary = starting_salary
        monthly_salary = annual_salary / 12

        # Simulate 36 months
        for month in range(1, months + 1):
            current_savings += current_savings * (annual_return / 12)
            current_savings += monthly_salary * rate

            if month % 6 == 0:
                annual_salary += annual_salary * semi_annual_raise
                monthly_salary = annual_salary / 12

        # Check if within tolerance
        if abs(current_savings - down_payment) <= tolerance:
            best_rate = rate
            break
        elif current_savings < down_payment:
            low = mid + 1
        else:
            high = mid - 1

    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)
