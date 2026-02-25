l = [3,5,6,"Hello",True]
print(l)
print(type(l))
print(l[0])
print(l[2])
print(l[4])

if 7 in l:
    print("Yes")
else:
    print("No")


if "Hello" in l:
    print("Present")
else:
    print("Absent")

lst = [i for i in range(4)]

print(lst)

evn = [i*i for i in range(10) if i%2==0]
print(evn)