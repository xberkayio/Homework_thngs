from math import ceil

# Task 1.1
name = "Alex"
age = 20
print("Name:", name, "Age:", age)
print(f"Name: {name}, Age: {age}")

# Task 1.2
number_1 = 15
number_2 = 27
sum_result = number_1 + number_2
print(f"The sum is: {sum_result}")

# Task 1.3
rectangle_length = 8
rectangle_width = 5
rectangle_area = rectangle_length * rectangle_width
print(f"The area of the rectangle is: {rectangle_area}")

# Task 1.4
my_number = 24.5
print(type(my_number))

# Task 1.5
a = 5
b = 10
print(a, b)
temporary = a
a = b
b = temporary
print(a, b)

# Task 1.6
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
print(f"{user_name}, you are {user_age} years old. In 10 years, you will be {user_age + 10} years old.")

# Task 1.7
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number (not 0): "))
print("Sum:", first_number + second_number)
print("Difference:", first_number - second_number)
print("Product:", first_number * second_number)
print("Quotient:", first_number / second_number)

# Task 1.8
celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C = {fahrenheit}°F")

# Task 1.9
card_name = input("Enter your name: ")
card_profession = input("Enter your profession: ")
card_city = input("Enter your city: ")
print("=== Business Card ===")
print(f"Name: {card_name}")
print(f"Profession: {card_profession}")
print(f"City: {card_city}")
print("====================")

# Homework A1
first_name = input("First name: ")
last_name = input("Last name: ")
favourite_number = input("Favourite number: ")
print(f"My name is {first_name} {last_name} and my favourite number is {favourite_number}.")

# Homework A2
product = 100 * 37
print(f"The product of 100 and 37 is {product}.")

# Homework A3
pi = 3.14159
radius = 7
circle_area = pi * radius * radius
print(f"The area of the circle is: {circle_area}")

# Homework A4
integer_1 = int(input("Enter the first integer: "))
integer_2 = int(input("Enter the second integer: "))
print("Sum:", integer_1 + integer_2)
print("Difference:", integer_1 - integer_2)
print("Product:", integer_1 * integer_2)

# Homework A5
a = 5
b = 10
c = 15
print(a, b, c)
temporary = a
a = c
c = b
b = temporary
print(a, b, c)

# Homework B1
item_price = float(input("Enter item price in RUB: "))
quantity = int(input("Enter quantity: "))
total_price = item_price * quantity
print(f"Total: {total_price:.2f} RUB")

# Homework B2
room_length = float(input("Enter room length in metres: "))
room_width = float(input("Enter room width in metres: "))
floor_area = room_length * room_width
paint_cans = ceil(floor_area / 8)
print(f"Floor area: {floor_area:.2f} m^2")
print(f"Paint cans needed: {paint_cans}")

# Homework B3
student_last_name = input("Enter your last name: ")
student_first_name = input("Enter your first name: ")
student_patronymic = input("Enter your patronymic: ")
print(f"Hello, {student_first_name} {student_patronymic}!")

# Homework C
profile_name = input("Name: ")
profile_age = int(input("Age: "))
profile_university = input("University: ")
profile_faculty = input("Faculty: ")
profile_city = input("City: ")
years_until_30 = 30 - profile_age
print(f"Name: {profile_name}")
print(f"Age: {profile_age}")
print(f"University: {profile_university}")
print(f"Faculty: {profile_faculty}")
print(f"City: {profile_city}")
print(f"Years until age 30: {years_until_30}")

# Bonus
distance_km = float(input("Enter distance in kilometres: "))
distance_metres = distance_km * 1000
distance_miles = distance_km * 0.621371
distance_feet = distance_km * 3280.84
print(f"Metres: {distance_metres:.2f} m")
print(f"Miles: {distance_miles:.2f} miles")
print(f"Feet: {distance_feet:.2f} ft")
