# Part A Q1
s = "winter"
print(s[1:5:2], s[-1])

# Part A Q2
text = "  Blue! blue  "
text = text.strip().lower().replace("!", "")
print(text.find("blue"))

# Part A Q3
a = [2, 4, 2]
a.remove(2)
print(a)

# Part A Q4
nums = [-2, 0, 3, 4]
doubled = [n * 2 for n in nums]
print(doubled)
print(nums[::-1])

# Part A Q5
point = (4, 12)
a = {1, 2, 3}
b = {3, 4}
print(point[::-1])
print(sorted(a & b))
print(sorted(a | b))

# Part A Q6
data = {"A": {"scores": [10, 20]}, "B": {"scores": [30]}}
data["A"]["scores"].append(40)
for name, record in data.items():
  print(name, record["scores"][-1])

# Part B Task 1
text = input()
words = text.strip().split()
clean = []
for word in words:
  clean.append(word.replace("!", ""))
result = "-".join(clean)
print(result)
print(result.find("blue"))

# Part B Task 2
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
common = set(a) & set(b)
large = [x for x in common if x > 5]
large.sort()
print(large)
print(sorted(set(a) | set(b)))

# Part B Task 3
n = int(input())
data = {}
for i in range(n):
  city, name = input().split()
  if city not in data:
    data[city] = []
  data[city].append(name)
for city, names in data.items():
  print(city, len(names))

# Extra practice
nested = {"Mon": {"tea": 2, "juice": 1}}
day = nested["Mon"]
day["tea"] = day.get("tea", 0) + 3
day["water"] = day.get("water", 0) + 2
for label, counts in nested.items():
  total = 0
  for qty in counts.values():
    total += qty
  print(label, total)

# Bonus
points = [(1, 4), (2, 3), (1, 4)]
unique = set(points)
print(sorted(unique))
print(len(unique))
