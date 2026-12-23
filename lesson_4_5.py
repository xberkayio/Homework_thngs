# Task 4.1: Basic calculator
a = float(input("First number: "))
b = float(input("Second number: "))

print(f"Sum:        {a + b:12,.2f}")
print(f"Difference: {a - b:12,.2f}")
print(f"Product:    {a * b:12,.2f}")
print(f"Quotient:   {a / b:12,.2f}")

# Task 4.2: Extended calculator
a = float(input("First number: "))
b = float(input("Second number: "))

print(f"Floor division: {a // b}")
print(f"Remainder: {a % b}")
print(f"Power: {a ** b}")
print(f"Average: {(a + b) / 2:.2f}")
print(f"A is {a / b:.1%} of B")

# Task 4.3: Calculator report
a = float(input("First number: "))
b = float(input("Second number: "))

print(f"a > b: {a > b}")
print(f"Both positive: {a > 0 and b > 0}")
print(f"A divisible by B: {a % b == 0}")
print(f"Division result is whole: {a / b == a // b}")

# Task 4.4: File size converter
size = float(input("Size in bytes: "))

print(f"KB: {size / 1024:.2f}")
print(f"MB: {size / 1024 ** 2:.2f}")
print(f"GB: {size / 1024 ** 3:.2f}")
print(f"Decimal GB: {size / 1000 ** 3:.2f}")

# Task 4.5: Big time converter
total_seconds = int(input("Seconds: "))
seconds_in_year = 365 * 24 * 60 * 60

years = total_seconds // seconds_in_year
remaining_seconds = total_seconds % seconds_in_year
days = remaining_seconds // (24 * 60 * 60)
remaining_seconds = remaining_seconds % (24 * 60 * 60)
hours = remaining_seconds // 3600
remaining_seconds = remaining_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(f"{years} years {days} days {hours} h {minutes} min {seconds} s")

# Task 4.6: Space distances
distance = float(input("Distance in km: "))
speed_of_light = 299_792.458
astronomical_unit = 149_597_870.7
light_year = 9.461e12

print(f"Light-seconds: {distance / speed_of_light:.3e}")
print(f"AU: {distance / astronomical_unit:.3e}")
print(f"Light-years: {distance / light_year:.3e}")

# Task 4 Quiz: Predict the output
print(7 // 2, 7 % 2)
print(2 + 3 * 2 ** 2)
print(10 / 5)
print("5" + "3")
print(round(2.5), round(3.5))
print(f"{1234.5678:,.2f}")
print(-7 // 2)
print(5 > 3 and 2 > 4 or not False)
print(bool("0"), bool(0))
a = 5
a += 3
a *= 2
print(a)

# Task 4.A1: Length converter
metres = float(input("Metres: "))
print(f"Kilometres: {metres / 1000:.3f}")
print(f"Miles: {metres / 1609.344:.3f}")
print(f"Feet: {metres * 3.28084:.3f}")

# Task 4.A2: Minutes converter
total_minutes = int(input("Minutes: "))
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{hours} h {minutes} min")

# Task 4.A3: Weight converter
kg = float(input("Weight in kg: "))
pounds_total = kg * 2.20462
pounds = int(pounds_total)
ounces = (pounds_total - pounds) * 16
print(f"{pounds} pounds and {ounces:.2f} ounces")

# Task 4.A4: Large number
large_number = 2 ** 64
print(f"{large_number:,}")
print(f"{large_number:.3e}")

# Task 4.A5: Quiz review
# Floor division rounds down to -4.
print(-7 // 2)

# Task 4.B1: Data plan
monthly_gb = float(input("Monthly GB limit: "))
daily_mb = float(input("MB used per day: "))
total_mb = monthly_gb * 1024
days_left = total_mb // daily_mb
mb_left = total_mb % daily_mb
print(f"Days until limit: {days_left:.0f}")
print(f"MB left over: {mb_left:.2f}")

# Task 4.B2: Age in seconds
birth_year = int(input("Birth year: "))
age_years = 2026 - birth_year
age_seconds = age_years * 365 * 24 * 60 * 60
print(f"Age in seconds: {age_seconds:,}")
print(f"Scientific notation: {age_seconds:.3e}")

# Task 4.B3: Cooking scaler
grams_for_four = float(input("Grams for 4 servings: "))
servings = float(input("Desired servings: "))
scaled_grams = grams_for_four / 4 * servings
rounded_grams = round(scaled_grams / 5) * 5
print(f"Required grams: {rounded_grams:.0f}")

# Task 4.C1: Universal converter
length_metres = float(input("Length in metres: "))
data_bytes = float(input("Data in bytes: "))
time_seconds = int(input("Time in seconds: "))

print(f"{'Unit':<15}{'Value':>15}")
print(f"{'Kilometres':<15}{length_metres / 1000:>15.3f}")
print(f"{'Miles':<15}{length_metres / 1609.344:>15.3f}")
print(f"{'Feet':<15}{length_metres * 3.28084:>15.3f}")
print(f"{'KB':<15}{data_bytes / 1024:>15.3f}")
print(f"{'MB':<15}{data_bytes / 1024 ** 2:>15.3f}")
print(f"{'GB':<15}{data_bytes / 1024 ** 3:>15.3f}")
print(f"{'Minutes':<15}{time_seconds / 60:>15.3f}")
print(f"{'Hours':<15}{time_seconds / 3600:>15.3f}")
print(f"{'Days':<15}{time_seconds / 86400:>15.3f}")

# Bonus 4: Predict the output
print(8 // 3, 8 % 3)
print(2 ** 3 + 4)
print(12 / 4 + 1)
print(bool("hello"), bool(""))
x = 6
x += 4
x *= 2
print(x)

# Task 5.1: Even or odd and number sign
n = int(input("Number: "))
if n % 2 == 0:
  print("Even")
else:
  print("Odd")

if n > 0:
  print("Positive")
elif n < 0:
  print("Negative")
else:
  print("Zero")

# Task 5.2: Largest of three numbers
a = float(input("First number: "))
b = float(input("Second number: "))
c = float(input("Third number: "))
largest = a
if b > largest:
  largest = b
if c > largest:
  largest = c
print(f"Largest: {largest}")

# Task 5.3: Grade converter
score = int(input("Score: "))
if score < 0 or score > 100:
  print("Invalid score")
elif score >= 90:
  print("A")
elif score >= 75:
  print("B")
elif score >= 60:
  print("C")
else:
  print("F")

# Task 5.4: Leap year
year = int(input("Year: "))
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
if is_leap:
  print(f"{year} is a leap year")
else:
  print(f"{year} is not a leap year")

# Task 5.5: Door report
age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"
if age < 18:
  print("Sorry, 18+ only")
elif not has_id:
  print("Show your ID, please")
else:
  print("Welcome!")

# Task 5.6: Ternary drills
n = int(input("Number: "))
message = "positive" if n > 0 else "not positive"
absolute_value = n if n >= 0 else -n
file_message = "1 file" if n == 1 else f"{n} files"
print(message)
print(absolute_value)
print(file_message)

# Task 5.7: Cinema ticket
age = int(input("Age: "))
day_type = input("Day type (weekday/weekend): ")
is_student = input("Student? (yes/no): ") == "yes"
if age < 6:
  price = 0
elif day_type == "weekend":
  price = 500
else:
  if is_student:
    price = 250
  else:
    price = 350
print(f"Ticket price: {price}")

# Task 5.8: Triangle classifier
a = float(input("Side 1: "))
b = float(input("Side 2: "))
c = float(input("Side 3: "))
if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
  print("Not a triangle")
elif a == b and b == c:
  print("Equilateral")
elif a == b or a == c or b == c:
  print("Isosceles")
else:
  print("Scalene")

# Task 5.9: Smart Calculator
a = float(input("a: "))
operator = input("op: ")
b = float(input("b: "))

if operator == "+":
  result = a + b
elif operator == "-":
  result = a - b
elif operator == "*":
  result = a * b
elif operator == "/":
  if b == 0:
    result = None
    print("Cannot divide by zero")
  else:
    result = a / b
elif operator == "//":
  if b == 0:
    result = None
    print("Cannot divide by zero")
  else:
    result = a // b
elif operator == "%":
  if b == 0:
    result = None
    print("Cannot divide by zero")
  else:
    result = a % b
elif operator == "**":
  result = a ** b
else:
  result = None
  print(f"Unknown operator: {operator}")

if result is not None:
  display_result = int(result) if result == int(result) else result
  print(f"{a} {operator} {b} = {display_result}")

# Task 5.A1: Number sign
number = float(input("Number: "))
if number > 0:
  print("positive")
elif number < 0:
  print("negative")
else:
  print("zero")

# Task 5.A2: Temperature advice
temperature = int(input("Temperature: "))
if temperature < 0:
  print("coat")
elif temperature <= 15:
  print("jacket")
elif temperature <= 25:
  print("t-shirt")
else:
  print("stay in the shade")

# Task 5.A3: Day name
day_number = int(input("Day number: "))
if day_number == 1:
  print("Monday")
elif day_number == 2:
  print("Tuesday")
elif day_number == 3:
  print("Wednesday")
elif day_number == 4:
  print("Thursday")
elif day_number == 5:
  print("Friday")
elif day_number == 6:
  print("Saturday")
elif day_number == 7:
  print("Sunday")
else:
  print("Invalid day")

# Task 5.A4: Compare word lengths
word1 = input("First word: ")
word2 = input("Second word: ")
if len(word1) > len(word2):
  print(f"{word1} is longer")
elif len(word2) > len(word1):
  print(f"{word2} is longer")
else:
  print("Same length")

# Task 5.A5: Ternary practice
number = int(input("Number: "))
year = int(input("Year: "))
age = int(input("Age: "))
parity = "even" if number % 2 == 0 else "odd"
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
leap_message = "leap year" if is_leap else "not a leap year"
status = "adult" if age >= 18 else "minor"
print(parity)
print(leap_message)
print(status)

# Task 5.B1: BMI calculator
weight = float(input("Weight in kg: "))
height = float(input("Height in metres: "))
bmi = weight / height ** 2
if bmi < 18.5:
  category = "underweight"
elif bmi < 25:
  category = "normal"
elif bmi < 30:
  category = "overweight"
else:
  category = "obese"
print(f"BMI: {bmi:.1f}")
print(category)

# Task 5.B2: Electricity bill
kwh = float(input("Electricity used in kWh: "))
if kwh <= 100:
  bill = kwh * 5.0
elif kwh <= 300:
  bill = 100 * 5.0 + (kwh - 100) * 6.5
else:
  bill = 100 * 5.0 + 200 * 6.5 + (kwh - 300) * 8.0
print(f"Total: {bill:.2f}")

# Task 5.B3: Quadratic equation
import math

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
discriminant = b ** 2 - 4 * a * c
if discriminant > 0:
  root1 = (-b + math.sqrt(discriminant)) / (2 * a)
  root2 = (-b - math.sqrt(discriminant)) / (2 * a)
  print(f"Two roots: {root1:.2f}, {root2:.2f}")
elif discriminant == 0:
  root = -b / (2 * a)
  print(f"One root: {root:.2f}")
else:
  print("No real roots")

# Task 5.C1: Door report v3
age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"
is_member = input("Member? (yes/no): ") == "yes"
money = float(input("Money: "))

if age < 18:
  print("Sorry, 18+ only")
elif not has_id:
  print("Show your ID, please")
elif is_member and money >= 100:
  print("VIP welcome!")
elif is_member:
  print("Welcome, member!")
elif money >= 10:
  print("Welcome! You can buy a drink.")
else:
  print("Welcome!")

# Bonus 5: Rock-Paper-Scissors
player1 = input("Player 1 (rock/paper/scissors): ")
player2 = input("Player 2 (rock/paper/scissors): ")

if (player1 != "rock" and player1 != "paper" and player1 != "scissors") or (player2 != "rock" and player2 != "paper" and player2 != "scissors"):
  print("Invalid move")
elif player1 == player2:
  print("Draw")
elif (player1 == "rock" and player2 == "scissors") or (player1 == "paper" and player2 == "rock") or (player1 == "scissors" and player2 == "paper"):
  print("Player 1 wins")
else:
  print("Player 2 wins")
