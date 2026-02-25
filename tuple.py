tup = (1,2,3,"Hello", True)
print(type(tup))
print(tup)
print(tup[4])

if "Hello" in tup:
    print("Present")
else:
    print("Absent")

countries = ("India","USA","China","Bangladesh")
temp = list(countries)
temp.append("Pakistan")
countries = tuple(temp)
print(countries)

tuple1 = (0,1,2,3,2,1,3,0)
res = tuple1.count(3)
print("Total Count : ", res)

length = len(tuple1)
print("Length is : ", length)