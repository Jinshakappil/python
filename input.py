# message = input("Tell me something, and I will repeat it back to you: ")
# print(message)

# name = input("Please enter your name: ")
# print(f"\nHello, {name}!")

age = input("How old are you? ")
age = int(age)
print(age)


if age >= 18:
    print("\nYou are old enough to vote!")
else:
    print("\nYoure too young to vote yet.")
    print("\nPlease register to vote as soon as you turn 18!")


number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)
if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")

prompt="\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. " 
message = ""
while message != 'quit':
    message = input(prompt)
    print(message)
    if message != 'quit':
        print(message)  