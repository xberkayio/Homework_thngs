# Task 14.1
student = {'name': 'Mia', 'city': 'Kazan', 'year': 1}
print(student['name'])
print(student['city'])
student['city'] = 'Samara'
student['course'] = 'Python'
print(student)

# Task 14.2
prices = {'tea': 80, 'coffee': 120, 'juice': 100}
product = input('Product: ').strip().lower()
if product in prices:
  print(prices[product])
else:
  print('Not found')

# Task 14.3
stock = {'pen': 5, 'book': 0, 'bag': 3}
total = 0
empty = []
for name, quantity in stock.items():
  print(name, quantity)
  total += quantity
  if quantity == 0:
    empty.append(name)
print('Total:', total)
print('Empty:', empty)

# Task 14.4
word = input('Word: ').lower()
counts = {}
for ch in word:
  if ch != ' ':
    counts[ch] = counts.get(ch, 0) + 1
print(counts)

# Task 14.5
sentence = input('Sentence: ').lower()
words = sentence.split()
counts = {}
for word in words:
  counts[word] = counts.get(word, 0) + 1
if len(counts) == 0:
  print('No words')
else:
  best_word = ''
  best_count = 0
  for word, count in counts.items():
    if count > best_count:
      best_word = word
      best_count = count
  print(best_word, best_count)

# Task 14.6
students = {
  'Mia': {'scores': [84, 91]},
  'Leo': {'scores': [70, 80]}
}
print("Mia's second score:", students['Mia']['scores'][1])
students['Leo']['scores'].append(95)
print('Leo:', students['Leo']['scores'])

# Task 14.7
words = input('Words: ').split()
groups = {}
for word in words:
  length = len(word)
  if length not in groups:
    groups[length] = []
  groups[length].append(word)
print(groups)

# Task 14.8
students = {
  'Mia': [80, 100],
  'Leo': [],
  'Zoe': [70]
}
total = 0
count = 0
for name, scores in students.items():
  if len(scores) == 0:
    print(name, 'No grades')
  else:
    student_total = 0
    for score in scores:
      student_total += score
      total += score
      count += 1
    average = student_total / len(scores)
    print(name, f'{average:.1f}')
if count > 0:
  print('Overall:', f'{total / count:.1f}')

# Task 14.9
students = {}
while True:
  command = input('Command (1 add student, 2 add grade, 3 report, 0 exit): ')
  if command == '1':
    sid = input('ID: ').strip()
    name = input('Name: ').strip()
    if sid == '' or name == '':
      print('Invalid input')
    elif sid in students:
      print('Duplicate ID')
    else:
      students[sid] = {'name': name, 'scores': []}
  elif command == '2':
    sid = input('ID: ').strip()
    if sid not in students:
      print('Unknown ID')
    else:
      score = int(input('Score: '))
      if score < 0 or score > 100:
        print('Invalid score')
      else:
        students[sid]['scores'].append(score)
  elif command == '3':
    if len(students) == 0:
      print('No students')
    else:
      for sid, record in students.items():
        if len(record['scores']) == 0:
          print(sid, record['name'], 'No grades')
        else:
          total = 0
          for score in record['scores']:
            total += score
          average = total / len(record['scores'])
          print(sid, record['name'], f'{average:.1f}')
  elif command == '0':
    break
  else:
    print('Unknown command')

# Homework 14.1
student = {'name': 'Mia', 'year': 1}
student['year'] = 2
student['city'] = 'Kazan'
print(student)

# Homework 14.2
points = {'Ann': 12, 'Bob': 8, 'Cy': 15}
total = 0
above = []
for name, score in points.items():
  total += score
  if score > 10:
    above.append(name)
print('Total:', total)
print('Above 10:', above)

# Homework 14.3
text = input('Text: ').lower()
counts = {}
for word in text.split():
  counts[word] = counts.get(word, 0) + 1
for word, count in counts.items():
  print(word, count)

# Homework 14.4
city_by_person = {'Ann': 'A', 'Bob': 'B', 'Cy': 'A'}
people_by_city = {}
for person, city in city_by_person.items():
  if city not in people_by_city:
    people_by_city[city] = []
  people_by_city[city].append(person)
print(people_by_city)

# Homework 14.5
stock_a = {'a': 2, 'b': 1}
stock_b = {'b': 3, 'c': 5}
merged = stock_a.copy()
for name, quantity in stock_b.items():
  merged[name] = merged.get(name, 0) + quantity
print('Merged:', merged)
print('First:', stock_a)
print('Second:', stock_b)

# Homework 14.6
students = {
  'Mia': [80, 90],
  'Leo': []
}
for name, scores in students.items():
  if len(scores) == 0:
    print(name, 'No grades')
  else:
    highest = scores[0]
    for score in scores:
      if score > highest:
        highest = score
    print(name, highest)
