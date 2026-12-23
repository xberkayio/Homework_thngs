# Task 11.1
name = input("Full name: ")
print("First letter:", name[0])
print("Last letter:", name[-1])
print("Length:", len(name))
print("First three:", name[:3])
print("Last three:", name[-3:])
print("Reversed:", name[::-1])
print("Every second:", name[::2])

# Task 11.2
word = input("Word: ")
n = len(word)
if n % 2 == 1:
  print("Middle:", word[n // 2])
else:
  print("Middle:", word[n // 2 - 1:n // 2 + 1])
print("Halves:", word[:n // 2] + "|" + word[n // 2:])

# Task 11.3
first = input("First word: ")
second = input("Second word: ")
shift = -1
if len(first) == len(second):
  for k in range(len(first)):
    if first[k:] + first[:k] == second:
      shift = k
      break
if shift == -1:
  print("Not a rotation")
else:
  print("Shift:", shift)

# Task 11.4
sentence = input("Sentence: ").strip()
if sentence != "":
  sentence = sentence[0].upper() + sentence[1:]
  if not sentence.endswith("."):
    sentence = sentence + "."
print(sentence)
print("Words:", len(sentence.split()))
low = sentence.lower()
vowels = low.count("a") + low.count("e") + low.count("i") + low.count("o") + low.count("u")
print("Vowels:", vowels)
print("'text' at:", low.find("text"))

# Task 11.5
sentence = input("Sentence: ")
words = sentence.split()
longest = ""
capitalized = ""
for word in words:
  if len(word) > len(longest):
    longest = word
  capitalized += word[0].upper() + word[1:] + " "
print("Longest:", longest, len(longest))
print("Joined:", "-".join(words))
print("Capitalized:", capitalized.strip())

# Task 11.6
word = input("Lowercase word: ")
k = int(input("Shift: "))
alphabet = "abcdefghijklmnopqrstuvwxyz"
result = ""
for ch in word:
  i = alphabet.find(ch)
  if i == -1:
    result += ch
  else:
    result += alphabet[(i + k) % 26]
print(result)

# Task 11.7
full_name = input("Full name: ").strip().lower()
email = input("Email: ").strip().lower()
name_parts = full_name.split()
login = name_parts[0][0] + "." + name_parts[-1]
at = email.find("@")
email_valid = email.count("@") == 1 and at > 0 and "." in email[at + 1:] and not email.endswith(".") and " " not in email
print("Login:", login)
print("Email valid:", email_valid)
if email_valid:
  print("Domain:", email[at + 1:])

# Homework A1
word = input("Word: ")
print("First and last:", word[0] + word[-1])
print("Without first and last:", word[1:-1])
print("Palindrome:", word == word[::-1])

# Homework A2
text = input("Text: ")
snake_case = text.strip().replace(" ", "_").lower()
print(snake_case)

# Homework A3
date = input("Date (dd.mm.yyyy): ")
date_parts = date.split(".")
print(date_parts[2] + "-" + date_parts[1] + "-" + date_parts[0])

# Homework B1
sentence = input("Sentence: ")
words = sentence.split()
count = 0
for word in words:
  if word[0].lower() in "aeiou":
    count += 1
print("Words starting with a vowel:", count)
print("Reversed sentence:", " ".join(words[::-1]))

# Homework B2
text = input("Text: ")
sub = input("Substring: ")
start = 0
count = 0
if sub != "":
  position = text.find(sub, start)
  while position != -1:
    print("Position:", position)
    count += 1
    start = position + 1
    position = text.find(sub, start)
print("Total:", count)

# Homework C
record = input("Record: ")
record_parts = record.split(";")
clean_name = record_parts[0].strip().title()
clean_email = record_parts[1].strip().lower()
phone = record_parts[2].strip().replace(" ", "").replace("-", "")
phone_digits = 0
for ch in phone:
  if ch.isdigit():
    phone_digits += 1
email_at = clean_email.find("@")
clean_email_valid = clean_email.count("@") == 1 and email_at > 0 and "." in clean_email[email_at + 1:] and not clean_email.endswith(".") and " " not in clean_email
clean_name_parts = clean_name.lower().split()
clean_login = clean_name_parts[0][0] + "." + clean_name_parts[-1]
print("Name:", clean_name)
print("Email:", clean_email)
print("Email valid:", clean_email_valid)
print("Phone:", phone)
print("Phone digits:", phone_digits)
print("Login:", clean_login)
