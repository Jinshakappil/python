alien_0={'color':'green','points':5,}
alien_1={'color':'yellow','points':10}
alien_2={'color':'red','points':15}
print(alien_0['color'])
print(alien_0['points'])
alien_0['x_position']=0
alien_0['y_position']=25
print(alien_0)
aliens=[alien_0,alien_1,alien_2]
print("aliens",aliens)
for alien in aliens:
    print(alien)

numbers = [{'value':1,'key':'first'},{'value':2,'key':'second'}]
print(numbers)
numbers.append({'value':3,'key':'third'})
print(numbers)

data =[]
for number in numbers:
    if number['value']==1:
        print("number",number)
        data.append(number)
print(data)
# excersise
alien_0={'x_position':0,'y_position':25,'speed':'medium'}
print("Original x-position: " + str(alien_0['x_position']))
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    x_increment = 3
alien_0['x_position'] = alien_0['x_position'] + x_increment
print("New x-position: " + str(alien_0['x_position']))
del alien_0['speed']
print(alien_0)

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }
print("Sarah's favorite language is " +
    favorite_languages['sarah'].title() +
    ".")

#
alien_0 ={'color': 'green', 'speed': 'slow'}
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)

#
user_0={
    'username': 'efermi',
    'first': 'enrico',
    'last': 'fermi',
    }
for keys, values in user_0.items():
        print("\nKey: " + keys)
        print("Value: " + values)

#
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }
for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " +
        language.title() + ".")

#
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }

for name in favorite_languages.keys():
    print(name.title())

#
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }
friends = ['phil', 'sarah']
for name in favorite_languages.keys():
    print(name.title())
    if name in friends:
        print(" Hi " + name.title() +
            ", I see your favorite language is " +
            favorite_languages[name].title() + "!")

# 

data_set ={
    'anu':'c',
    'zain':'d',
    'farzna':'k',
    'hari':'e'
}
for name in sorted (data_set.keys()):
        print(f"{name.title()}, thank you for taking the poll.")
for name in sorted (data_set.values()):
        print(f"{name.title()}, thank you for taking the poll.")
#
users={
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
        },
        'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
        },

}
for username, user_info in users.items():
    print("\nUsername: " + username)
    full_name = user_info['first'] + " " + user_info['last']
    location = user_info['location']
    print("\tFull name: " + full_name.title())
    print("\tLocation: " + location.title())    
  