# Task 12.1
temps = [18, 22, 20, 17, 25]
above = 0
total = 0
for t in temps:
  total += t
  if t > 20:
    above += 1
print('First:', temps[0])
print('Last:', temps[-1])
print('Above 20:', above)
print(f'Average: {total / len(temps):.1f}')

# Task 12.2
data = [5, 8, 11, 14, 17, 20]
evens = []
for x in data:
  if x % 2 == 0:
    evens.append(x)
print(data)
print(evens)

# Task 12.3
data = [1, 2, 3, 4, 5]
k = int(input('Rotate by: '))
if len(data) > 0:
  k = k % len(data)
  rotated = data[k:] + data[:k]
else:
  rotated = []
print(rotated)
print('Original:', data)

# Task 12.4
movies = ['Coco', 'Soul', 'Up']
movies.append('Inside Out')
movies[1] = 'Luca'
removed = movies.pop(0)
print('Current:', movies)
print('Removed:', removed)
print('Alphabetical:', sorted(movies))

# Task 12.5
scores = [12, 20, 12, 9, 15]
ranking = sorted(scores, reverse=True)
score_copy = scores.copy()
score_copy.remove(min(score_copy))
print('Original:', scores)
print('Ranking:', ranking)
print('After drop:', score_copy)

# Task 12.6
letters = ['a', 'b', 'a', 'c', 'b', 'd']
unique = []
for letter in letters:
  if letter not in unique:
    unique.append(letter)
print(unique)
print(letters)

# Task 12.L1
nums = [-3, 0, 2, 5]
squares = [n * n for n in nums]
positive = [n for n in nums if n > 0]
positive_squares = [n * n for n in nums if n > 0]
print(squares)
print(positive)
print(positive_squares)

positive_squares_loop = []
for n in nums:
  if n > 0:
    positive_squares_loop.append(n * n)
print(positive_squares_loop)

# Task 12.L2
names = [' ann ', '', ' BOB', ' ', ' eve ']
clean = [name.strip().upper() for name in names if name.strip() != '']
print(clean)

# Task 12.L3
text = ' 12 -3 0 7 4 -8 '
numbers = [int(p) for p in text.split()]
result = [n * n for n in numbers if n > 0 and n % 2 == 0]
print(numbers)
print(result)

# Homework A1
numbers = []
for i in range(5):
  numbers.append(float(input('Number: ')))
print('Smallest:', min(numbers))
print('Largest:', max(numbers))
print('Sum:', sum(numbers))

# Homework A2
values = [3, -5, 0, -2, 8, -1]
for i in range(len(values)):
  if values[i] < 0:
    values[i] = 0
print(values)

# Homework A3
items = ['a', 'b', 'c', 'd', 'e']
reversed_items = items[::-1]
print('Original:', items)
print('Reversed:', reversed_items)

# Homework B1
names = ['Anna', 'Alexander', 'Eve', 'Michael', 'Bo', 'Petrova']
long_names = [name for name in names if len(name) >= 5]
print(long_names)

# Homework B2
first = [1, 4, 7, 10]
second = [2, 3, 8, 12]
merged = []
i = 0
j = 0
while i < len(first) and j < len(second):
  if first[i] <= second[j]:
    merged.append(first[i])
    i += 1
  else:
    merged.append(second[j])
    j += 1
while i < len(first):
  merged.append(first[i])
  i += 1
while j < len(second):
  merged.append(second[j])
  j += 1
print(merged)

# Homework C1
reading_list = ['The Hobbit', '1984', 'Dune', 'Animal Farm']
print('Reading list:', reading_list)
old_position = int(input('Position to move: '))
new_position = int(input('New position: '))
if 1 <= old_position <= len(reading_list) and 1 <= new_position <= len(reading_list):
  moved_title = reading_list.pop(old_position - 1)
  reading_list.insert(new_position - 1, moved_title)
  print('Updated list:', reading_list)
else:
  print('Invalid position')

# Bonus
new_title = input('New title: ').strip()
if new_title != '' and new_title.lower() not in [title.lower() for title in reading_list]:
  reading_list.append(new_title)
else:
  print('Title already exists or is empty')
print('Final list:', reading_list)
