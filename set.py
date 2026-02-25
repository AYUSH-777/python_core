s = {2,4,2,6}
print(s)

info = {"Carla",19,3,True,19}
print(info)


for value in info:
    print(value)

s1 = {2,4,6}
s2 = {1,4,5,6}
print(s1.union(s2))
print(s1.intersection(s2))

s.add(7)

print(s)