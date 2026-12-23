# Task 6.1
weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

if height <= 0:
  print("Invalid height")
else:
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

# Task 6.2
weight = float(input("Parcel weight (kg): "))
order_total = float(input("Order total: "))

if weight < 0:
  print("Invalid weight")
elif order_total >= 3000:
  shipping = 0
  print(f"Shipping: {shipping:.2f}")
else:
  if weight < 1:
    shipping = 150
  elif weight <= 5:
    shipping = 300
  else:
    shipping = 300 + (weight - 5) * 60
  print(f"Shipping: {shipping:.2f}")

# Task 6.3
hour = int(input("Hour (0-23): "))

if hour < 0 or hour > 23:
  print("Invalid hour")
elif hour >= 22 or hour <= 5:
  print("night")
elif hour <= 11:
  print("morning")
elif hour <= 17:
  print("afternoon")
else:
  print("evening")

# Task 6.4
a = float(input("Side a: "))
b = float(input("Side b: "))
c = float(input("Side c: "))

ok = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a

if not ok:
  print("Not a triangle")
else:
  if a == b == c:
    side_type = "Equilateral"
  elif a == b or b == c or a == c:
    side_type = "Isosceles"
  else:
    side_type = "Scalene"

  if a >= b and a >= c:
    longest = a
    short1 = b
    short2 = c
  elif b >= a and b >= c:
    longest = b
    short1 = a
    short2 = c
  else:
    longest = c
    short1 = a
    short2 = b

  difference = short1 ** 2 + short2 ** 2 - longest ** 2
  if abs(difference) < 0.001:
    angle_type = "Right-angled"
  elif difference > 0:
    angle_type = "Acute"
  else:
    angle_type = "Obtuse"

  print(side_type)
  print(angle_type)

# Task 6.5
day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0

if year <= 0 or month < 1 or month > 12:
  print("Invalid date")
else:
  if month == 2:
    if is_leap:
      days_in_month = 29
    else:
      days_in_month = 28
  elif month == 4 or month == 6 or month == 9 or month == 11:
    days_in_month = 30
  else:
    days_in_month = 31

  if 1 <= day <= days_in_month:
    print("Valid date")
  else:
    print("Invalid date")

# Task 6.6
password = input("Password: ")

if password == "":
  print("Invalid password")
else:
  uppercase_present = password != password.lower()
  non_letter_present = not password.isalpha()

  if len(password) < 8:
    strength = "weak"
  elif uppercase_present and non_letter_present:
    strength = "strong"
  elif uppercase_present or non_letter_present:
    strength = "medium"
  else:
    strength = "weak"

  print(strength)

# Task 6.7
arrival = int(input("Arrival hour: "))
departure = int(input("Departure hour: "))
resident_answer = input("Resident card? (yes/no): ")

if arrival < 0 or arrival > 23 or departure < 0 or departure > 23:
  print("Invalid: hour must be from 0 to 23")
elif departure < arrival:
  print("Invalid: departure before arrival")
else:
  hours = departure - arrival
  paid_hours = hours - 1
  if paid_hours < 0:
    paid_hours = 0

  if hours <= 1:
    total = 0
  elif hours <= 4:
    total = (hours - 1) * 100
  else:
    total = 300 + (hours - 4) * 150

  total = total / 2 if resident_answer == "yes" else total
  print(f"Paid hours: {paid_hours}")
  print(f"Total: {total:.2f}")

# Homework A1
age = int(input("Age: "))

if age < 0:
  print("Invalid age")
elif age < 12:
  print("child")
elif age <= 17:
  print("teen")
elif age <= 64:
  print("adult")
else:
  print("senior")

# Homework A2
temperature = float(input("Temperature: "))

# 0 is ice and 100 is steam.
if temperature <= 0:
  print("ice")
elif temperature < 100:
  print("liquid")
else:
  print("steam")

# Homework A3
score = float(input("Exam score: "))

if score < 0 or score > 100:
  print("Invalid score")
elif score >= 85:
  print("distinction")
elif score >= 70:
  print("merit")
elif score >= 50:
  print("pass")
else:
  print("fail")

# Homework A4
amount = int(input("Amount in rubles: "))

if amount < 0:
  print("Invalid amount")
else:
  notes_100 = amount // 100
  remainder = amount % 100
  notes_50 = remainder // 50
  remainder = remainder % 50
  notes_10 = remainder // 10
  remainder = remainder % 10
  print(f"100-ruble notes: {notes_100}")
  print(f"50-ruble notes: {notes_50}")
  print(f"10-ruble notes: {notes_10}")
  print(f"Remaining rubles: {remainder}")

# Homework A5
month = int(input("Month (1-12): "))

if month == 12 or month == 1 or month == 2:
  print("winter")
elif 3 <= month <= 5:
  print("spring")
elif 6 <= month <= 8:
  print("summer")
elif 9 <= month <= 11:
  print("autumn")
else:
  print("Invalid month")

# Homework B1
distance = float(input("Distance (km): "))
hour = int(input("Hour (0-23): "))

if distance < 0:
  print("Invalid distance")
elif hour < 0 or hour > 23:
  print("Invalid hour")
else:
  fare = 100 + 20 * distance
  if hour >= 22 or hour <= 5:
    fare = fare * 1.5
  if fare < 150:
    fare = 150
  print(f"Taxi fare: {fare:.2f}")

# Homework B2
speed = float(input("Speed: "))
speed_limit = float(input("Speed limit: "))

if speed < 0 or speed_limit < 0:
  print("Invalid speed")
elif speed <= speed_limit:
  print("No fine")
elif speed - speed_limit <= 20:
  print("Fine: 500")
elif speed - speed_limit <= 40:
  print("Fine: 1500")
else:
  print("Fine: 5000")
  print("Licence suspended")

# Homework B3
x = float(input("x: "))
y = float(input("y: "))

if x == 0 and y == 0:
  print("Origin")
elif x == 0:
  print("Y-axis")
elif y == 0:
  print("X-axis")
elif x > 0 and y > 0:
  print("First quadrant")
elif x < 0 and y > 0:
  print("Second quadrant")
elif x < 0 and y < 0:
  print("Third quadrant")
else:
  print("Fourth quadrant")

# Homework C
age = int(input("Age: "))
day_type = input("Day (weekday/weekend): ")
hour = int(input("Hour (0-23): "))
student_answer = input("Student? (yes/no): ")

if age < 0 or hour < 0 or hour > 23:
  print("Invalid input")
elif day_type != "weekday" and day_type != "weekend":
  print("Invalid day")
elif student_answer != "yes" and student_answer != "no":
  print("Invalid student answer")
else:
  # Assumed ticket prices
  if age < 6:
    price = 0
  elif age < 18:
    if day_type == "weekday":
      price = 200
    else:
      price = 300
  else:
    if day_type == "weekday":
      price = 400
    else:
      price = 500

  if hour >= 18 and price > 0:
    price = price + 100
  if student_answer == "yes" and price > 0:
    price = price * 0.8

  print(f"Ticket price: {price:.2f}")

# Bonus
day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0

if year <= 0 or month < 1 or month > 12:
  print("Invalid date")
else:
  if month == 2:
    if is_leap:
      days_in_month = 29
    else:
      days_in_month = 28
  elif month == 4 or month == 6 or month == 9 or month == 11:
    days_in_month = 30
  else:
    days_in_month = 31

  if day < 1 or day > days_in_month:
    print("Invalid date")
  else:
    day_of_year = day
    if month > 1:
      day_of_year += 31
    if month > 2:
      if is_leap:
        day_of_year += 29
      else:
        day_of_year += 28
    if month > 3:
      day_of_year += 31
    if month > 4:
      day_of_year += 30
    if month > 5:
      day_of_year += 31
    if month > 6:
      day_of_year += 30
    if month > 7:
      day_of_year += 31
    if month > 8:
      day_of_year += 31
    if month > 9:
      day_of_year += 30
    if month > 10:
      day_of_year += 31
    if month > 11:
      day_of_year += 30

    print(f"Day of the year: {day_of_year}")
