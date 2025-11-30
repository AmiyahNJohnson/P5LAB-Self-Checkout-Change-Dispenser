# Amiyah Johnson
# November 30, 2025
# P5LAB – Self-Checkout Change Dispenser
# This program simulates a self-checkout machine. It generates a random total owed,
# asks the user for the amount of cash inserted, calculates the change owed,
# and breaks the change down into dollars, quarters, dimes, nickels, and pennies.

import random

def disperse_change(change):
"""Breaks down the change into dollars, quarters, dimes, nickels, and pennies."""

# Convert to cents to avoid floating-point issues
cents = int(round(change * 100))

dollars = cents // 100
cents %= 100

quarters = cents // 25
cents %= 25

dimes = cents // 10
cents %= 10

nickels = cents // 5
cents %= 5

pennies = cents

print("Change Owed:")
print(f"Dollars: {dollars}")
print(f"Quarters: {quarters}")
print(f"Dimes: {dimes}")
print(f"Nickels: {nickels}")
print(f"Pennies: {pennies}")


def main():
# Generate random total owed
total_owed = round(random.uniform(0.01, 100.00), 2)
print(f"Total owed: ${total_owed}")

# Ask user for the cash provided
cash_given = float(input("Enter the amount of cash provided: $"))

# Calculate change
change = round(cash_given - total_owed, 2)

if change < 0:
print("Not enough cash provided.")
return

print(f"Change to return: ${change}")

# Disperse the change
disperse_change(change)


# Call the main function
main()
