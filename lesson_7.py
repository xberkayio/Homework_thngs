import random

# Task 7.1
number = int(input("Number: "))
i = 1
while i <= 10:
  print(f"{number} x {i} = {number * i}")
  i += 1

# Task 7.2
n = int(input("n: "))
if n <= 0:
  print("n must be positive")
else:
  total = 0
  i = 1
  while i <= n:
    total += i
    i += 1
  average = total / n
  print(f"Sum: {total}")
  print(f"Average: {average:.2f}")

# Task 7.3
number = int(input("Positive number: "))
digit_count = 0
digit_sum = 0
while number > 0:
  digit = number % 10
  digit_sum += digit
  digit_count += 1
  number //= 10
print(f"Digits: {digit_count}")
print(f"Sum of digits: {digit_sum}")

# Task 7.4
start = int(input("Start: "))
n = start
while n > 0:
  print(n)
  n -= 1
print("Liftoff!")

n = start
while n > 0:
  print(n)
  n -= 2

# Task 7.5
attempts = 0
while True:
  age = int(input("Age: "))
  if 0 <= age <= 120:
    break
  attempts += 1
  if attempts == 3:
    print("Giving up")
    break
  print("Try again")

# Task 7.6
total = 0
while True:
  print("1 - Add a number")
  print("2 - Show the total")
  print("3 - Reset")
  print("0 - Exit")
  choice = int(input("Choice: "))
  if choice == 1:
    number = float(input("Number: "))
    total += number
  elif choice == 2:
    print(f"Total: {total}")
  elif choice == 3:
    total = 0
  elif choice == 0:
    break
  else:
    print("Unknown option")

# Task 7.7
secret = random.randint(1, 100)
tries = 0
while True:
  guess = int(input("Guess (1-100): "))
  if guess < 1 or guess > 100:
    print("Guess must be from 1 to 100")
    continue
  tries += 1
  if guess == secret:
    print(f"Correct! Tries: {tries}")
    break
  elif guess < secret:
    print("Higher")
  else:
    print("Lower")

# Task 7.8
balance = 1000
attempts = 0
pin_ok = False
while attempts < 3:
  pin = input("PIN: ")
  if pin == "1234":
    pin_ok = True
    print("Welcome!")
    break
  attempts += 1
  print(f"Wrong PIN, {3 - attempts} tries left")

if not pin_ok:
  print("Card blocked")
else:
  operations = 0
  while True:
    print("1 - Balance")
    print("2 - Withdraw")
    print("3 - Deposit")
    print("0 - Exit")
    choice = int(input("Choice: "))
    if choice == 0:
      break
    elif choice == 1:
      operations += 1
      print(f"Balance: {balance}")
    elif choice == 2:
      operations += 1
      amount = int(input("Amount: "))
      if amount > 500:
        print("Max 500 per withdrawal")
        continue
      elif amount % 100 != 0:
        print("Multiples of 100 only")
        continue
      elif amount > balance:
        print("Not enough balance")
        continue
      balance -= amount
      print(f"Dispensed {amount}. Balance: {balance}")
    elif choice == 3:
      operations += 1
      amount = int(input("Amount: "))
      if amount > 0:
        balance += amount
        print(f"Deposited {amount}. Balance: {balance}")
    else:
      print("Unknown option")
  print(f"Bye. {operations} operations, final balance {balance}")

# Homework A1
n = 2
while n <= 50:
  print(n, end=" ")
  n += 2
print()

# Homework A2
n = int(input("Factorial number: "))
if n < 0:
  print("Invalid number")
else:
  product = 1
  i = 1
  while i <= n:
    product *= i
    i += 1
  print(f"Factorial: {product}")

# Homework A3
number = int(input("Number to reverse: "))
original = number
reversed_number = 0
while number > 0:
  digit = number % 10
  reversed_number = reversed_number * 10 + digit
  number //= 10
print(f"{original} -> {reversed_number}")

# Homework A4
n = 1
square_count = 0
while n * n < 500:
  print(n * n)
  square_count += 1
  n += 1
print(f"Count: {square_count}")

# Homework A5
number = int(input("Number (negative to stop): "))
count = 0
largest = 0
while number >= 0:
  count += 1
  if count == 1 or number > largest:
    largest = number
  number = int(input("Number (negative to stop): "))
print(f"Count: {count}")
if count > 0:
  print(f"Largest: {largest}")
else:
  print("No numbers entered")

# Homework B1
balance = float(input("Starting balance: "))
target = float(input("Target: "))
monthly_deposit = float(input("Monthly deposit: "))
yearly_rate = float(input("Yearly interest (%): "))
monthly_rate = yearly_rate / 100 / 12
months = 0
if balance >= target:
  print("Months: 0")
  print(f"Final balance: {balance:.2f}")
elif monthly_deposit <= 0 and monthly_rate <= 0:
  print("Target cannot be reached")
else:
  while balance < target:
    balance += balance * monthly_rate
    balance += monthly_deposit
    months += 1
  print(f"Months: {months}")
  print(f"Final balance: {balance:.2f}")

# Homework B2
n = int(input("Starting number for Collatz: "))
steps = 0
while n != 1:
  if n % 2 == 0:
    n //= 2
  else:
    n = 3 * n + 1
  steps += 1
print(f"Steps: {steps}")

# Homework B3
password = "python123"
attempts = 0
while attempts < 5:
  entered_password = input("Password: ")
  if entered_password == password:
    print("Access granted")
    break
  attempts += 1
  if attempts == 5:
    print("Account locked")
  else:
    print("Wrong password")

# Homework C
while True:
  item = input("Choose water, juice, cola, chips or exit: ")
  if item == "exit":
    break
  elif item == "water":
    price = 15
  elif item == "juice":
    price = 20
  elif item == "cola":
    price = 25
  elif item == "chips":
    price = 30
  else:
    print("Unknown item")
    continue

  inserted = 0
  while inserted < price:
    coin = int(input("Insert coin (1, 2, 5, 10): "))
    if coin == 1 or coin == 2 or coin == 5 or coin == 10:
      inserted += coin
    else:
      print("Coin not accepted")
  print(f"Dispensed {item}")
  print(f"Change: {inserted - price}")

# Homework Bonus
if False:
  # Bug 1: the counter does not change; add n += 1 inside the loop.
  n = 1
  while n <= 5:
    print(n)

if False:
  # Bug 2: the counter moves away from the condition; use n += 1.
  n = 1
  while n <= 5:
    n -= 1

if False:
  # Bug 3: n skips 10; use a condition such as n < 10.
  n = 0
  while n != 10:
    n += 3

if False:
  # Bug 4: continue skips the step; move n += 1 before continue.
  n = 0
  while n < 10:
    if n % 2 == 0:
      continue
    n += 1
