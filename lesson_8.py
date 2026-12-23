import random

# Task 8.1
number = int(input("Number: "))
for i in range(1, 11):
  print(f"{number} x {i} = {number * i}")

start = int(input("Countdown start: "))
for n in range(start, 0, -2):
  print(n, end=" ")
print()

for n in range(7, 71, 7):
  print(n, end=" ")
print()

# Task 8.2
sum_thirds = 0
for n in range(3, 301, 3):
  sum_thirds += n

sum_odds = 0
for n in range(1, 100, 2):
  sum_odds += n

print("Sum of every third number:", sum_thirds)
print("Sum of odd numbers:", sum_odds)

# Task 8.3
for row in range(1, 6):
  for col in range(row):
    print("*", end="")
  print()

for row in range(5, 0, -1):
  for col in range(row):
    print("*", end="")
  print()

# Task 8.4
print("   ", end="")
for col in range(1, 10):
  print(f"{col:3}", end="")
print()

for row in range(1, 10):
  print(f"{row:3}", end="")
  for col in range(1, 10):
    print(f"{row * col:3}", end="")
  print()

# Task 8.5
text = input("Sentence: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0

for ch in text.lower():
  if ch in "aeiou":
    vowels += 1
  elif ch.isalpha():
    consonants += 1
  elif ch.isdigit():
    digits += 1
  elif ch == " ":
    spaces += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)

# Task 8.6
password = input("Password: ")
has_upper = False
has_digit = False
has_symbol = False

for ch in password:
  if ch.isupper():
    has_upper = True
  if ch.isdigit():
    has_digit = True
  if not ch.isalpha() and not ch.isdigit() and ch != " ":
    has_symbol = True

features = has_upper + has_digit + has_symbol

if len(password) >= 8 and features == 3:
  print("Strong")
elif features >= 2:
  print("Medium")
else:
  print("Weak")

# Task 8.7
word = input("Lowercase word: ")
shift = int(input("Shift (1-25): "))
result = ""

for ch in word:
  if "a" <= ch <= "z":
    new_ch = chr((ord(ch) - 97 + shift) % 26 + 97)
    result += new_ch
  else:
    result += ch

print(result)

# Task 8.8
text = input("Text: ")
letters = 0
digits = 0
other = 0
words = 0
longest_word = ""
current_word = ""

if text != "":
  words = 1

for ch in text:
  if ch.isalpha():
    letters += 1
  elif ch.isdigit():
    digits += 1
  else:
    other += 1

  if ch == " ":
    if len(current_word) > len(longest_word):
      longest_word = current_word
    current_word = ""
    words += 1
  else:
    current_word += ch

if len(current_word) > len(longest_word):
  longest_word = current_word

print("Characters:", len(text))
print("Letters:", letters, "Digits:", digits, "Other:", other)
print("Words:", words)
print(f"Longest: {longest_word} ({len(longest_word)})")

for v in "aeiou":
  vowel_count = 0
  for ch in text.lower():
    if ch == v:
      vowel_count += 1
  print(v + ": " + "*" * vowel_count)

# Homework A1
for n in range(1, 21):
  if n % 3 == 0:
    print("Fizz", end=" ")
  else:
    print(n, end=" ")
print()

# Homework A2
n = int(input("n: "))
square_sum = 0
for i in range(1, n + 1):
  square_sum += i ** 2

formula_sum = n * (n + 1) * (2 * n + 1) / 6
print("Loop sum:", square_sum)
print("Formula:", formula_sum)

# Homework A3
word = input("Word: ")
reversed_word = ""
for i in range(len(word) - 1, -1, -1):
  reversed_word += word[i]
print(reversed_word)

# Homework A4
sentence = input("Sentence: ").lower()
letter = input("Letter: ").lower()
letter_count = 0

for ch in sentence:
  if ch == letter:
    letter_count += 1

print("Count:", letter_count)

# Homework A5
for row in range(4):
  for col in range(6):
    print("#", end="")
  print()

print()

for row in range(4):
  for col in range(6):
    if row == 0 or row == 3 or col == 0 or col == 5:
      print("#", end="")
    else:
      print(" ", end="")
  print()

# Homework B1
n = int(input("Number (2 or more): "))
is_prime = True
divisor = 0

if n < 2:
  is_prime = False
else:
  for d in range(2, n):
    if n % d == 0:
      is_prime = False
      divisor = d
      break

if is_prime:
  print("Prime")
else:
  print("Not prime")
  if divisor != 0:
    print("Divisor:", divisor)

# Homework B2
word = input("Word: ")
is_palindrome = True

for i in range(len(word) // 2):
  if word[i] != word[len(word) - 1 - i]:
    is_palindrome = False
    break

print("Palindrome:", is_palindrome)

# Homework B3
text = "aaabccdddd"
result = ""
current = text[0]
run_count = 1

for i in range(1, len(text)):
  if text[i] == current:
    run_count += 1
  else:
    result += current + str(run_count) + " "
    current = text[i]
    run_count = 1

result += current + str(run_count)
print(result)

# Homework C
score = 0

for round_number in range(1, 11):
  a = random.randint(1, 10)
  b = random.randint(1, 10)
  answer = int(input(f"{a} x {b} = "))

  if answer == a * b:
    score += 1

print(f"Score: {score}/10")
print("*" * score)

