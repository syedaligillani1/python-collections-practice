names = ["Ali", "Sara", "John"]

for name in names:
    print(name)


for i in range(5):
    print(i) # 0 1 2 3 4


for j in range(2, 6):
    print(j) # 2 3 4 5 doesnt include 6 but includes 2


user = {"name": "Ali", "age": 22}

for k in user.keys(): 
    print(k) # name age

for v in user.values():
    print(v) # Ali 22

for x in user.items():
    print(x) # ('name', 'Ali') ('age', 22)

'''
** imp rules

for x in dict: → keys

dict.keys() → keys

dict.values() → values

dict.items() → key and value
'''
