
cars=['Audi','bmw','subaru','toyota']
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())

age =19
if age>1:
    print("its age below")
else:
        print("its age above")

if age>1 and age >10:
    print("its age below")
else:
        print("its age above")

if age >=1 or age >=10:
    print("its age below")
else:
        print("its age above")  

banned_users = ['andrew', 'carolina', 'david']
user = 'marie'
if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")

#
alien_color =['red','green','yellow']
if red in alien_color:
    print("player earned 5 points")
elif green in alien_color:
    print("player earned 10 points")
elif yellow in alien_color:
    print("player earned 15 points")