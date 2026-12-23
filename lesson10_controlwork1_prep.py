# Part A

# Q1
print(10 / 3, 10 // 3, 10 % 3)

# Q2
price = 12345.678
print(f"{price:,.2f}")
print(f"{price:.1f}")

# Q3
number = int("7")
text = "0"
print(number, bool(text))

# Q4
score = 85
if score >= 90:
  print("A")
elif score >= 75:
  print("B")
else:
  print("C")

# Q5
count = 1
total = 0
while count <= 3:
  total += count
  count += 1
print(total)

# Q6
for row in range(2):
  for col in range(3):
    print(row, col)

# Task 1
amount = float(input("Amount: "))
rate = float(input("Rate: "))
fee = float(input("Commission %: "))
received = amount * rate * (1 - fee / 100)
print(f"Received: {received:,.2f}")
print(f"Full thousands: {int(received) // 1000}")

# Task 2
hours = int(input("Hours: "))
resident = input("Resident? ").strip().lower() == "yes"

if hours <= 0:
  print("Invalid hours")
else:
  if hours <= 1:
    fee = 0
  elif hours <= 3:
    fee = (hours - 1) * 100
  else:
    fee = 200 + (hours - 3) * 150

  if resident:
    fee = fee / 2

  print(f"Fee: {fee:g}")

# Task 3
count = 0
total = 0
largest = 0

while True:
  n = int(input("Number (0 to stop): "))
  if n == 0:
    break

  count += 1
  total += n

  if n > largest:
    largest = n

  temp = n
  digit_sum = 0
  digit_count = 0

  while temp > 0:
    digit = temp % 10
    digit_sum += digit
    digit_count += 1
    temp = temp // 10

  print(f"Digit sum: {digit_sum}")
  print(f"Digits: {digit_count}")

print(f"Count: {count}, sum: {total}, max: {largest}")

# Bonus
size = int(input("Size: "))
for row in range(size):
  for col in range(size):
    print("*", end="")
  print()
