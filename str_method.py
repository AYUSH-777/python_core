a = "Harry"
print(len(a))
print(a.upper())
print(a.lower())

b = "!!!Harry!!!!"
print(b.rstrip("!"))

c = "!!!Harry!!!Harry!!!"
print(c.replace("Harry","John"))

d = "!!!Harry !!Harry! Harry!!!"
print(d.split(" "))

e = "my namE"
print(e.capitalize())

print(a.count("Harry"))
print(c.endswith("!"))

str2 = "Python is easy to learn"
print(str2.find("Python"))
print(str2.startswith("Python"))
print(str2.endswith("learn"))

str3 = "Pythonisgreatestof2025"
print(str3.isalnum())
print(str3.isalpha())
str4 = "PythonisALfhdxdsjdTTT"
print(str4.isalpha())
print(str4.islower())
str5 = "ahdhjsjs"
print(str5.islower())