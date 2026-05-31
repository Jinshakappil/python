
guests = ["Albert Einstein", "APJ Abdul Kalam", "Ada Lovelace"]
print(f"Dear {guests[0]}, I would like to invite you to dinner.")
print(f"Dear {guests[1]}, I would like to invite you to dinner.")
print(f"Dear {guests[2]}, I would like to invite you to dinner.")
guests[0]='Neenu'
print(f"Dear {guests[0]}, I would like to invite you to dinner.")
guests.insert(0,'hari')
guests.insert(2,'meena')
guests.append('jini')
print(guests)
pop_guest = guests.pop(0)
print('sorry for not coming',pop_guest)
pop_guest = guests.pop(1)
print('sorry for not coming',pop_guest)
print(guests)
pop_guest = guests.pop(2)
print(guests)
print('sorry for not coming',pop_guest)
del guests[0]
print(guests)
del guests[0]
print(guests)