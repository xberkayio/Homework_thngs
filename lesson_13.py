# Task 13.1
point = (3, -2)
x, y = point
moved = (x + 2, y - 1)
print('x:', x, 'y:', y)
print('Moved:', moved)
print('Original:', point)

# Task 13.2
records = [('Amina', 82), ('Boris', 57), ('Dina', 91)]
passed = []
for name, score in records:
  if score >= 60:
    passed.append(name)
print(passed)

# Task 13.3
best_records = [('Amina', 82), ('Boris', 57), ('Dina', 91)]
if len(best_records) == 0:
  print('No records')
else:
  best_name, best_score = best_records[0]
  for name, score in best_records[1:]:
    if score > best_score:
      best_name = name
      best_score = score
  print(best_name, best_score)

# Task 13.4
visits = ['ann', 'bob', 'ann', 'eve', 'bob']
people = set(visits)
print('Visits:', visits)
print('Distinct people:', len(people))
print('Extra repeat visits:', len(visits) - len(people))
print('Names:', sorted(people))

# Task 13.5
python_club = {'ann', 'bob', 'dan'}
design_club = {'bob', 'eve'}
print('Either:', sorted(python_club | design_club))
print('Both:', sorted(python_club & design_club))
print('Python only:', sorted(python_club - design_club))
print('Design only:', sorted(design_club - python_club))
print('Exactly one:', sorted(python_club ^ design_club))

# Task 13.6
required = {'python', 'git'}
entered_text = ' python SQL python '
entered_skills = set(entered_text.strip().lower().split())
missing = required - entered_skills
extra = entered_skills - required
ready = required <= entered_skills
print('Ready:', ready)
print('Missing:', sorted(missing))
print('Extra:', sorted(extra))

# Task 13.7
names = ['ann', 'bob', 'ann', 'cy', 'bob']
seen = set()
unique_names = []
for name in names:
  if name not in seen:
    seen.add(name)
    unique_names.append(name)
print(unique_names)

# Task 13.8
raw = [' Python ', 'SQL', 'python', '', ' ', ' Git']
normalised = {name.strip().lower() for name in raw if name.strip()}
print(sorted(normalised))
print('Count:', len(normalised))

# Task 13.9
a = {'ann', 'bob'}
b = {'bob', 'cy'}
c = {'bob', 'dan'}
exactly_one = (a - b - c) | (b - a - c) | (c - a - b)
all_three = a & b & c
print('Exactly one:', sorted(exactly_one))
print('All three:', sorted(all_three))

# Task 13.10
registered = {'ann', 'bob', 'cy', 'dan'}
logs = [
  (' Python ', 'Ann'), ('python', 'BOB'),
  ('Data', 'bob'), ('data', 'Cy'),
  ('python', 'ann'), ('data', 'Eve')
]
python_attendees = set()
data_attendees = set()
for topic, person in logs:
  topic = topic.strip().lower()
  person = person.strip().lower()
  if topic == 'python':
    python_attendees.add(person)
  elif topic == 'data':
    data_attendees.add(person)
attended = python_attendees | data_attendees
both_topics = python_attendees & data_attendees
exactly_one_topic = python_attendees ^ data_attendees
absent = registered - attended
unexpected = attended - registered
print('Attended:', sorted(attended))
print('Both:', sorted(both_topics))
print('Exactly one:', sorted(exactly_one_topic))
print('Absent:', sorted(absent))
print('Unexpected:', sorted(unexpected))
print('Unique visitors:', len(attended))

# Task H1
values = (8, 3, 8, 1, 5)
print('Ends:', values[0], values[-1])
print('Slice:', values[1:4])
print('Count:', values.count(8))
print('Index:', values.index(1))
print('Tuple:', values)

# Task H2
text = 'red blue red green blue'
words = text.split()
distinct_words = set(words)
print('Total:', len(words))
print('Distinct:', len(distinct_words))
print('Words:', sorted(distinct_words))

# Task H3
guests = {'ann', 'bob'}
guests.add('cy')
guests.update(['bob', 'dan'])
guests.discard('eve')
guests.remove('ann')
print(sorted(guests))

# Task H4
a = {'python', 'git', 'sql'}
b = {'git', 'sql', 'linux'}
c = {'git', 'web'}
print('Shared:', sorted(a & b & c))
print('Only in a:', sorted(a - b - c))

# Task H5
text_a = 'python makes code clear'
text_b = 'clear code helps teams'
words_a = set(text_a.lower().split())
words_b = set(text_b.lower().split())
common_words = words_a & words_b
combined_words = words_a | words_b
if len(combined_words) == 0:
  score = 100.0
else:
  score = 100 * len(common_words) / len(combined_words)
print('Common words:', sorted(common_words))
print(f'Score: {score:.1f}%')

# Task H6
bookings = [(1, 2), (1, 3), (1, 2), (2, 1), (1, 3), (1, 3)]
unique_seats = set(bookings)
repeated_seats = set()
for seat in unique_seats:
  if bookings.count(seat) > 1:
    repeated_seats.add(seat)
extra_records = len(bookings) - len(unique_seats)
print('Unique seats:', len(unique_seats))
print('Repeated seat IDs:', len(repeated_seats))
print('Extra records:', extra_records)
