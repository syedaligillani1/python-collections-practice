'''nums = {1, 2, 3, 3, 2}
print(nums) #1,2,3 (no duplicates)

skills = {"Python", "JavaScript", "React"}

print("Python" in skills)   # True
print("Django" in skills)  # False

s = {10, 20, 30}

s.add(40)    # add element

print(s)   # {10, 20, 30, 40} - CAN BE UNORDERED

a = {1, 2, 3}
b = {3, 4, 4}

print(a | b) # union {1,2,3,4}
print(a & b) # intersection {3}
print(a - b) # difference {1,2}
'''

users = [
    {"name": "Ali", "age": 22, "active": True},
    {"name": "Sara", "age": 19, "active": False},
    {"name": "John", "age": 28, "active": True},
]




for user in users :
  print(user["name"])


count = 0 

for user in users :
    if user['active'] == False:
        count += 1

print(count)

for user in users :
    if user['active'] == True:
        count += 1

print(count)
