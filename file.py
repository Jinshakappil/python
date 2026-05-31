# from pathlib import Path

# path = Path('file.txt')
# # path.write_text('Hello World pythonn!')
# content = path.read_text()
# pi_string =''
# lines = content.splitlines()
# for line in lines:
#     pi_string += line
# print(pi_string)
# print(len(pi_string))
  

from pathlib import Path

path = Path('programming.pdf')
# path = Path('file.txt')
content=path.read_text()
lines = content.splitlines()
pi_string = ''
for line in lines:
    pi_string += line
print(pi_string)
print(len(pi_string))
print("string",pi_string[:53])

#
file = Path('programming.txt')
contents = "I love programming.\n"
contents += "I love creating new games.\n"
file.write_text(contents)

