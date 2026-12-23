# Task 2.1: Arithmetic operators
a = 17
b = 5

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")

# Task 2.2: Convert seconds
total = 3725
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print(f"{total} seconds = {hours} h {minutes} min {seconds} s")

# Task 2.3: Last digit and remainder
n = 2024
print(f"Last digit: {n % 10}")
print(f"Remainder: {n % 2}")

# Task 2.4: Average of test scores
score1 = 78
score2 = 91
score3 = 85
average = (score1 + score2 + score3) / 3
average_down = (score1 + score2 + score3) // 3

print(average)
print(type(average))
print(average_down)
print(type(average_down))

# Task 2.5: Sum and reverse digits
n = 47
tens = n // 10
ones = n % 10

print(f"Sum of digits: {tens + ones}")
print(f"Reversed number: {ones * 10 + tens}")

# Task 2.6: Receipt
price = 199.99
quantity = 3
discount_percent = 15
subtotal = price * quantity
discount = subtotal * discount_percent / 100
total = subtotal - discount

print(f"Subtotal: {subtotal:,.2f}")
print(f"Discount: {discount:,.2f}")
print(f"Total: {total:,.2f}")

# Task 2.7: Expressions
a = float(input("Enter a: "))
b = float(input("Enter b: "))

print(f"{(a + b) ** 2 / (a - b):.3f}")
print(f"{a + b ** 2 / a - b:.3f}")

# Task 2.8: Rounding
import math

x = 2.675
print(x, round(x), round(x, 2), int(x), math.floor(x), math.ceil(x))

x = 2.5
print(x, round(x), round(x, 2), int(x), math.floor(x), math.ceil(x))

x = 3.5
print(x, round(x), round(x, 2), int(x), math.floor(x), math.ceil(x))

x = -7 / 2
print(x, round(x), round(x, 2), int(x), math.floor(x), math.ceil(x))

# Task 2.9: Split the Bill
bill = float(input("Bill amount: "))
tip_percent = float(input("Tip (%): "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
each_pays = math.ceil(total / people)
change = each_pays * people - total

print("=== Split the Bill ===")
print(f"Tip:       {tip:10,.2f}")
print(f"Total:     {total:10,.2f}")
print(f"Each pays: {each_pays:10}")
print(f"Change:    {change:10,.2f}")

# Homework A1: Seven operations
a = 25
b = 4

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")

# Homework A2: Convert seconds
total_seconds = 100000
days = total_seconds // 86400
hours = (total_seconds % 86400) // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print(f"{days} days, {hours} hours, {minutes} minutes, {seconds} seconds")

# Homework A3: Sum and product of digits
n = 583
hundreds = n // 100
tens = (n // 10) % 10
ones = n % 10

print(f"Sum: {hundreds + tens + ones}")
print(f"Product: {hundreds * tens * ones}")

# Homework A4: Square root
number = 2 ** 0.5
print(f"{number:.1f}")
print(f"{number:.3f}")
print(f"{number:.6f}")

# Homework A5: Rectangle
length = 7.5
width = 3.2
area = length * width
perimeter = 2 * (length + width)

print(f"Area: {area:.2f}")
print(f"Perimeter: {perimeter:.2f}")

# Homework B1: Currency exchange
amount = float(input("Amount: "))
rate = float(input("Rate: "))
result = amount * rate

print(f"{result:,.2f} USD")

# Homework B2: Fuel calculator
distance = float(input("Distance: "))
litres_per_100_km = float(input("Litres per 100 km: "))
price_per_litre = float(input("Price per litre: "))

litres = distance * litres_per_100_km / 100
cost = litres * price_per_litre

print(f"Cost: {cost:.2f}")

# Homework B3: Time converter
total_minutes = int(input("Total minutes: "))
hours = total_minutes // 60
minutes = total_minutes % 60

print(f"{hours}h {minutes:02}min")

# Homework C: Loan estimator
amount = float(input("Loan amount: "))
yearly_rate = float(input("Yearly rate (%): "))
months = int(input("Months: "))

interest = amount * yearly_rate / 100 * months / 12
total_paid = amount + interest
monthly_payment = total_paid / months

print(f"Total paid: {total_paid:,.2f}")
print(f"Monthly payment: {monthly_payment:,.2f}")

# Bonus: BMI calculator
weight = float(input("Weight (kg): "))
height = float(input("Height (cm): "))
height_m = height / 100
bmi = weight / height_m ** 2

print(f"BMI: {bmi:.1f}")
print(f"round: {round(bmi)}")
print(f"floor: {math.floor(bmi)}")
print(f"ceil: {math.ceil(bmi)}")
