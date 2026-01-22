users = [
    {"name": "Ali", "age": 22, "active": True, "skills": ["Python", "Django"]},
    {"name": "Sara", "age": 19, "active": False, "skills": ["JavaScript"]},
    {"name": "John", "age": 28, "active": True, "skills": ["Python", "FastAPI"]},
    {"name": "Ayesha", "age": 17, "active": True, "skills": []}
]

# Task 1 :- Write code to print names of users who are: active and age ≥ 18
'''
for user in users:
    if user["active"] and user["age"] >= 18:
        print(user["name"])



count  = 0

for user in users :
    if (len(user["skills"]) > 0):
        count += 1           
print(count)


for user in users:

    if len(user["skills"]) == 0:
        print(user['name'] , "has no skills.")



for user in users:
    skills_count = len(user["skills"])
    print(user["name"], "has", skills_count, "skills")
'''

for user in users:
    if "Python" in user["skills"]:
        print (user["name"] , "(" , user["age"]  ,") - Python Developer")

    else: 
        print (user["name"] , "(" , user["age"]  ,") - Non Python Developer" ) 


total = 0 
active = 0
inactive = 0
python_dev = 0
no_skills = 0


for user in users:
    total += 1
    if user["active"]:
        active += 1
    else:
        inactive += 1
    if "Python" in user["skills"]:
        python_dev += 1
    if len(user["skills"]) == 0:
        no_skills += 1

print("Total users:", total)
print("Active users:", active)
print("Inactive users:", inactive)
print("Python developers:", python_dev)
print("Users with no skills:", no_skills)        

