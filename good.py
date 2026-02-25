import time

name = input("Enter your name : ")
hour = int(time.strftime('%H'))

if hour>=6 and hour<12:
    print("Good Morning : ",name)
elif hour>=12 and hour<17:
    print("Good AfterNoon : ",name)
elif hour>=17 and hour<21:
    print("Good Evening : ",name)
else:
    print("Good Night : ", name)

name = "ayush"
country = "india"

print(f"My name is {name} and i am from {country}")