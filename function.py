def greetinings():
    print("\nHello!")
greetinings()


def greetinings(name):
    print('\nhello',name.title())

greetinings("anu")


def describe_pet(animal_type, pet_name='lilli'):
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name.title() + ".")
describe_pet(animal_type = 'hamster', pet_name = 'harry')
# these two format are same
describe_pet(pet_name = 'harry', animal_type = 'hamster')
# default value will execute in petname 
describe_pet('hamster')

def get_formatted_name(first_name, last_name):
    full_name = first_name + ' ' + last_name
    return full_name.title()
musician = get_formatted_name('jimi', 'hendrix')
print(musician)

def build_person(first_name, last_name):
    person = {'first': first_name, 'last': last_name}
    return person
musician = build_person('jimi', 'hendrix')
print(musician) 

def build_person(first_name, last_name, age=None):
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person
musician = build_person('jimi', 'hendrix', age=27)
print(musician)

def show_completed_models(completed_models):
    for completed_model in completed_models:
        print(completed_model)

completed_models=['']
show_completed_models(completed_models)


un_printed_designs = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []
while un_printed_designs:
    current_design = un_printed_designs.pop()
    print("Printing model: " + current_design)
    completed_models.append(current_design)

# def build_profile(first, last, **user_info):
#     profile = {}
#     profile['first_name'] = first
#     profile['last_name'] = last
#     for key, value in user_info.items():
#         profile[key] = value
#     return profile 
# user_profile = build_profile('albert', 'einstein',
# location='princeton',
# field='physics')
# print(user_profile)
import module
module.build_profile('albert', 'einstein',
location='princeton',
field='physics')    

#
