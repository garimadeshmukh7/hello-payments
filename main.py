# main.py - Hello Payments
# Prints a welcome screen and an account summary for a fictional payments app.

print("*" * 40)          # "*" * 40 repeats the star 40 times
print("   Welcome to PayLite - Simple Payments")
print("*" * 40)
print()                  # an empty print() prints a blank line

print("Account holder:", "Anna de Vries")
print("Account number:", "NL00-PAYL-0001")
print("Currency:      ", "EUR")
print()

print("Recent transactions")
print("-" * 40)
print("Salary            +", 2500)
print("Rent              -", 1200)
print("Groceries         -", 85)
print("Day out           -", 150)
print("Coffee            -", 10)
print("Travel            -", 60)
print("-" * 40)
print("Balance:           ", 2500 - 1200 - 85 - 150 - 10 - 60, "EUR")
print()

print("Account holder:", "Henk de Vries")
print("Account number:", "NL01-PAYL-0001")
print("Currency:      ", "EUR")
print()

print("Recent transactions")
print("-" * 40)
print("Salary            +", 3500)
print("Rent              -", 1000)
print("Groceries         -", 100)
print("Day out           -", 170)
print("Coffee            -", 2)
print("Travel            -", 100)
print("-" * 40)
print("Balance:           ", 3500 - 1000 - 100 - 170 - 2 - 100, "EUR")
print()
print("Thank you for using PayLite!")