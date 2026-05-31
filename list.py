bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles)
print(bicycles[0])
print(bicycles[0].title())
print(bicycles[1])
print(bicycles[3])
# is -1 Acessing last element of this array 
print(bicycles[-1])

# name =['neenu','leena','meena']
# print(name)
# print(f'hello,{name[0]}')
# print(f'hello,{name[1]}')
# print(f'hello,{name[2]}')

name =['neenu','leena','meena']
# modifying
name[0]='anupana'
# adding
name.append('anu')
# insert into sepcified postion
name.insert(2,'arathi')
print("inserting 2nd position",name)
# removing
del name[1]
print("deleting 1st element",name)
name.pop()
print("pop last element",name)
name.pop(0)
print("pop first element",name)
name.remove('meena')
print("remove meena",name)
