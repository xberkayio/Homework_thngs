import random

# Task 9.1
n = int(input('Size: '))
print('         ', end='')
for c in range(1, n + 1):
  print(f'{c:3}', end='')
print()

for r in range(1, n + 1):
  print(f'{r:3}', end='')
  for c in range(1, n + 1):
    print(f'{r * c:3}', end='')
  print()

# Task 9.2
n = int(input('Size: '))
for r in range(1, n + 1):
  print(f'{r:3}', end='')
  for c in range(1, r + 1):
    print(f'{r * c:3}', end='')
  print()

# Task 9.3
number = int(input('Product: '))
found = 0
for r in range(1, 10):
  for c in range(1, 10):
    if r * c == number:
      print(f'{r} x {c}')
      found += 1
if found == 0:
  print('Not in the table')

# Task 9.4
n = int(input('Height: '))
for row in range(1, n + 1):
  for k in range(row):
    print('*', end='')
  print()

for row in range(n, 0, -1):
  for k in range(row):
    print('*', end='')
  print()

# Task 9.5
n = int(input('Height: '))
for row in range(1, n + 1):
  spaces = n - row
  stars = 2 * row - 1
  print(' ' * spaces + '*' * stars)

# Task 9.6
n = int(input('Size: '))
for r in range(n):
  for c in range(n):
    if r == 0 or r == n - 1 or c == 0 or c == n - 1:
      print('*', end='')
    else:
      print(' ', end='')
  print()

# Task 9.6 - optional diamond
n = int(input('Height: '))
for row in range(1, n + 1):
  print(' ' * (n - row) + '*' * (2 * row - 1))
for row in range(n - 1, 0, -1):
  print(' ' * (n - row) + '*' * (2 * row - 1))

# Task 9.7
n = int(input('Number: '))
found = 0
for d in range(2, n):
  if n % d == 0:
    found = d
    break
if found == 0:
  print(n, 'is prime')
else:
  print(n, 'is not prime - divisible by', found)

# Task 9.8
n = int(input('N: '))
count = 0
for number in range(2, n + 1):
  found = 0
  for d in range(2, number):
    if number % d == 0:
      found = d
      break
  if found == 0:
    print(number, end=' ')
    count += 1
print()
print('Count:', count)

# Task 9.9
n = int(input('Number: '))
if n < 2:
  print('Enter a number greater than 1')
else:
  d = 2
  while n > 1:
    while n % d == 0:
      print(d, end=' ')
      n //= d
    d += 1
  print()

# Task 9.10
secret = random.randint(1, 100)
tries = 0
won = False
while tries < 7:
  guess = int(input('Your guess: '))
  if guess < 1 or guess > 100:
    print('1-100 only')
    continue
  tries += 1
  if guess == secret:
    print(f'Correct in {tries} tries!')
    won = True
    break
  elif guess < secret:
    print('higher')
  else:
    print('lower')
if not won:
  print(f'You lost, it was {secret}')

# Task 9.11
low = 1
high = 100
tries = 0
found = False
while low <= high and tries < 7:
  guess = (low + high) // 2
  tries += 1
  answer = input(f'Is it {guess}? (h/l/y): ')
  if answer == 'y':
    print(f'Got it in {tries} tries')
    found = True
    break
  elif answer == 'h':
    low = guess + 1
  elif answer == 'l':
    high = guess - 1
  else:
    print('Use h, l or y')
if not found:
  if low > high:
    print('The answers are inconsistent')
  else:
    print('Could not guess in 7 tries')

# Task 9.12
best = 8
games = 0
while True:
  secret = random.randint(1, 100)
  tries = 0
  won = False
  while tries < 7:
    guess = int(input('Your guess: '))
    if guess < 1 or guess > 100:
      print('1-100 only')
      continue
    tries += 1
    if guess == secret:
      print(f'Correct in {tries} tries!')
      won = True
      if tries < best:
        best = tries
      break
    elif guess < secret:
      print('higher')
    else:
      print('lower')
  games += 1
  if not won:
    print(f'You lost, it was {secret}')
  again = input('Play again? (y/n): ')
  if again == 'n':
    break
if best == 8:
  print(f'No wins in {games} games')
else:
  print(f'Best: {best} tries in {games} games')

# Homework A1
print('   1  2  3  4  5')
for r in range(1, 6):
  print(f'{r:2}', end='')
  for c in range(1, 6):
    print(f'{r + c:3}', end='')
  print()

# Homework A2
n = int(input('Height: '))
for row in range(1, n + 1):
  for number in range(1, row + 1):
    print(number, end=' ')
  print()

# Homework A3
while True:
  n = int(input('Number (0 to stop): '))
  if n == 0:
    break
  found = 0
  for d in range(2, n):
    if n % d == 0:
      found = d
      break
  if n < 2:
    print('Not prime')
  elif found == 0:
    print('Prime')
  else:
    print('Not prime - divisible by', found)

# Homework B1
for p in range(2, 98):
  found_p = 0
  for d in range(2, p):
    if p % d == 0:
      found_p = d
      break
  q = p + 2
  found_q = 0
  for d in range(2, q):
    if q % d == 0:
      found_q = d
      break
  if found_p == 0 and found_q == 0:
    print(p, q)

# Homework B2
n = int(input('Height: '))
for row in range(1, n + 1):
  print(' ' * (n - row), end='')
  for number in range(1, row + 1):
    print(number, end='')
  for number in range(row - 1, 0, -1):
    print(number, end='')
  print()

# Homework C
lottery1 = random.randint(1, 10)
lottery2 = random.randint(1, 10)
while lottery2 == lottery1:
  lottery2 = random.randint(1, 10)
lottery3 = random.randint(1, 10)
while lottery3 == lottery1 or lottery3 == lottery2:
  lottery3 = random.randint(1, 10)

guess1 = int(input('Guess 1: '))
guess2 = int(input('Guess 2: '))
guess3 = int(input('Guess 3: '))
matched = 0
if guess1 == lottery1 or guess1 == lottery2 or guess1 == lottery3:
  matched += 1
if guess2 == lottery1 or guess2 == lottery2 or guess2 == lottery3:
  matched += 1
if guess3 == lottery1 or guess3 == lottery2 or guess3 == lottery3:
  matched += 1
print('Drawn numbers:', lottery1, lottery2, lottery3)
print('Matched:', matched)

# Bonus
secret_word = 'python'
guessed = ''
while True:
  display = ''
  for ch in secret_word:
    if ch in guessed:
      display += ch
    else:
      display += '_'
  print(display)
  if '_' not in display:
    print('You won!')
    break
  letter = input('Guess a letter: ')
  if letter not in guessed:
    guessed += letter
