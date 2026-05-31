from pathlib import Path
import json


number =[2, 3, 5, 7, 11, 13]

path = Path('number.json')
content = json.dumps(number)
print(content)
path.write_text(content)

path = Path('number.json')
content = path.read_text()
numbers = json.loads(content)
print(numbers)

#

