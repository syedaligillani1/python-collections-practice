# print("Python project setup complete")

# nums = [3, 6, 9, 12]
# print(nums[2])

# nums = [1, 2, 3]
# nums.append(5)
# nums.pop()
# print(nums)

# user = {"name": "Ali"}
# user["name"] = "Sara"
# user["age"] = 25
# print(user)

# user = {"name": "Ali", "email": "ali@example.com"}
# print(user.get("email", "email not found"))

users = [
    {"id": 1, "name": "Ali", "skills": ["Python", "Django"]},
    {"id": 2, "name": "Sara", "skills": ["JavaScript", "React"]},
    {"id": 3, "name": "John", "skills": ["Python", "FastAPI"]}
]

print(users[2]["name"]) # John

print(users[2]["skills"][0]) # Python

id = []

for user in users:
    id.append(user["id"])
    print(id) # [1, 2, 3]


python_users = []

for u in users:
    if "Python" in u["skills"]:
        python_users.append(u["name"])

print(python_users)


react_users = []

for u in users:
    if "React" in u["skills"]:
        react_users.append(u["name"])

print(react_users)

# "10" + 5   # error


x = 10 
print(type(x))

a = 10
b = 3

print(a + b)   # addition
print(a - b)   # subtraction
print(a * b)   # multiplication
print(a / b)   # division
print(a // b)   # floor division
print(a % b)   # modulus
print(a ** b)   # exponentiation

