places =['kerala','tamilnadu','karnadaka','delhi','goa','mumbai']
#Listing
for place in places:
    print(place)   
print(places)

#range
for value in range(1,90,15):
     print(value)
#numbers
numbers= list(range(1,9))
print(numbers)

#even numbers
even_numbers = list(range(2,11,2))
print(even_numbers)

#squares
squares = []
for value in range(1,11):
    square = value ** 2
    squares.append(square)
print(squares)

squares = []
for value in range(1,11):
    squares.append(value ** 2)
print(squares)

digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))
print(max(digits))
print(sum(digits))

squares = [value**2 for value in range(1,11)]
print(squares)

# excersise
for value in range(1,20):
    print(value)

numbers = list(range(1,1000001))
print("min numbers",min(numbers))
print("max numbers",max(numbers))
print("sum of numbers",sum(numbers))

odd_numbers = list(range(1,20,2))
print("odd numbers",odd_numbers)
multipleof_3=[]
for value in range(3,31,3):
    multipleof_3.append(value)
     
print("multiples of 3",multipleof_3)

cube=[]
for value in range(1,11):
    cube.append(value**3)
print("cube of numbers",cube)

cube = [value**3 for value in range(1,11)]
print("cube of numbers",cube)

# slicing
players = ['charles', 'martina', 'michael', 'florence', 'eli']
print("players",players)
print(players[0:3])
print(players[0:2])
print(players[0:3])
print(players[1:4])
print(players[:4])
print(players[2:])
print(players[-3:])
print("Entire list",players[:])
print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())

# copy list
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]
print("My favorite foods",my_foods)
print("Friend favorite foods",friend_foods)
my_foods.append('cannoli')
friend_foods.append('ice cream')
print("new My favorite foods",my_foods)
print("new Friend favorite foods",friend_foods)

# excersise
items =['pizza', 'falafel', 'carrot cake','cannoli','ice cream']
print("first three items are in the list are",items[0:3])
print("three items from the middle of the list are",items[1:4])
print("last three items from the list are",items[-3:])
# excersise
my_foods = ['pizza', 'falafel', 'carrot cake']
my_friend_foods = my_foods[:]
my_foods.append('cannoli')
my_friend_foods.append('ice cream')
print("My favorite foods")
for food in my_foods:
    print(food)
    
print("\nMy friend's favorite foods") 
for food in my_friend_foods:
    print(food)

# tuple
diamentions = (200, 50)
print(diamentions[0])
print(diamentions[1])
# diamentions[0] = 250  