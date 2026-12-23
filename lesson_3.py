# Task 3.1

a = 7
b = 3
print(f"{a} == {b} -> {a == b}")
print(f"{a} != {b} -> {a != b}")
print(f"{a} < {b} -> {a < b}")
print(f"{a} > {b} -> {a > b}")
print(f"{a} <= {b} -> {a <= b}")
print(f"{a} >= {b} -> {a >= b}")

# Task 3.2

age = int(input("How old are you? "))
print(f"Adult: {age >= 18}")
print(f"Teenager: {13 <= age <= 19}")

# Task 3.3

n = int(input("Enter a whole number: "))
print(f"Even: {n % 2 == 0}")
print(f"Positive: {n > 0}")
print(f"Two digits: {10 <= n <= 99}")

# Task 3.4

word1 = input("Enter the first word: ")
word2 = input("Enter the second word: ")
print(f"Identical: {word1 == word2}")
print(f"First comes earlier: {word1 < word2}")
print(f"First is longer: {len(word1) > len(word2)}")

# Task 3.5

print(0.1 + 0.2 == 0.3)
# The first result is False because of a tiny precision error.
print(round(0.1 + 0.2, 2) == 0.3)
# The second result is True because round() gives 0.30.
print(abs((0.1 + 0.2) - 0.3) < 0.0001)
# The third result is True because the difference is very small.

# Task 3.6

year = int(input("Enter a year: "))
is_leap_year = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(f"Leap year: {is_leap_year}")

# Task 3.7

age = int(input("Enter your age: "))
answer = input("Are you a student? (yes/no): ")
is_student = answer == "yes"
discount = age < 18 or age > 65 or is_student
print(f"Student: {is_student}")
print(f"Discount: {discount}")

# Task 3.8

print(int("42"), float("42"), bool("42"))
# int("3.7") gives ValueError.
print(float("3.7"), bool("3.7"))
print(int("0"), float("0"), bool("0"))
# int("") and float("") give ValueError.
print(bool(""))

# Review Lessons 1-3

name = input("Name: ")
age = int(input("Age: "))
height = float(input("Height, m: "))
bmi = 70 / height ** 2
years_to_30 = 30 - age
print(f"{name}: BMI {bmi:.1f}, {years_to_30} years to 30")
adult = age >= 18
healthy = 18.5 <= bmi < 25
print(f"Adult: {adult}, healthy BMI: {healthy}, both: {adult and healthy}")

# Task 3.9

age = int(input("Age: "))
has_id = input("Has ID? (yes/no): ") == "yes"
is_member = input("Member? (yes/no): ") == "yes"
money = float(input("Money: "))
can_enter = age >= 18 and has_id
free_entry = is_member and age < 25
can_buy_drink = can_enter and money >= 10
vip = is_member and age >= 30 and money >= 100
print("=== Door report ===")
print(f"Can enter:     {can_enter}")
print(f"Free entry:    {free_entry}")
print(f"Can buy drink: {can_buy_drink}")
print(f"VIP:           {vip}")
print("===================")

# Homework A.1

x = 12
y = 20
print(f"{x} == {y}: {x == y}")
print(f"{x} != {y}: {x != y}")
print(f"{x} < {y}: {x < y}")
print(f"{x} > {y}: {x > y}")
print(f"{x} <= {y}: {x <= y}")
print(f"{x} >= {y}: {x >= y}")

# Homework A.2

number = int(input("Enter a number: "))
print(f"Between 1 and 100: {1 <= number <= 100}")

# Homework A.3

word = input("Enter a word: ")
print(len(word) > 5 and word < "m")

# Homework A.4

A = True
B = True
print(A, B, A and B, A or B, not A)
A = True
B = False
print(A, B, A and B, A or B, not A)
A = False
B = True
print(A, B, A and B, A or B, not A)
A = False
B = False
print(A, B, A and B, A or B, not A)

# Homework A.5

print(int("7"), type(int("7")))
print(float("7"), type(float("7")))
print(str("7"), type(str("7")))
# int("7.0") gives ValueError.
print(int(float("7.0")), type(int(float("7.0"))))
print(float("7.0"), type(float("7.0")))
print(str("7.0"), type(str("7.0")))
print(int(7.9), type(int(7.9)))
print(float(7.9), type(float(7.9)))
print(str(7.9), type(str(7.9)))
print(int(True), type(int(True)))
print(float(True), type(float(True)))
print(str(True), type(str(True)))

# Homework B.1

password = input("Enter a password: ")
password_ok = len(password) >= 8 and password != "password"
print(f"Password is valid: {password_ok}")

# Homework B.2

side1 = float(input("First side: "))
side2 = float(input("Second side: "))
side3 = float(input("Third side: "))
triangle = side1 < side2 + side3 and side2 < side1 + side3 and side3 < side1 + side2
print(f"Can form a triangle: {triangle}")

# Homework B.3

temperature = float(input("Temperature: "))
rain = input("Is it raining? (yes/no): ")
is_raining = rain == "yes"
good_for_picnic = 20 <= temperature <= 30 and not is_raining
good_for_cinema = not good_for_picnic
print(f"Good for picnic: {good_for_picnic}")
print(f"Good for cinema: {good_for_cinema}")

# Homework C

average_grade = float(input("Average grade: "))
attendance = float(input("Attendance (%): "))
is_athlete = input("Are you an athlete? (yes/no): ") == "yes"
eligible = (average_grade >= 4.5 and attendance >= 80) or (is_athlete and average_grade >= 4.0)
high_grade = average_grade >= 4.8
good_attendance = attendance >= 95
print(f"Eligible: {eligible}")
print(f"High grade: {high_grade}")
print(f"Good attendance: {good_attendance}")

# Bonus

print(2 + 3 * 4)
print((2 + 3) * 4)
# Parentheses make addition happen before multiplication.

print(True or False and False)
print((True or False) and False)
# Without parentheses, and is evaluated before or.

print(10 - 4 - 3)
print(10 - (4 - 3))
# Parentheses change which subtraction happens first.

print(2 ** 3 ** 2)
print((2 ** 3) ** 2)
# Exponents are evaluated from right to left unless parentheses change the order.

print(7 + 8 / 2 // 3)
print((7 + 8) / 2 // 3)
# Parentheses make the addition happen before division.
