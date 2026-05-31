class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def sit(self):
        print(f"{self.name} is now sitting.")
    def roll_over(self):
        print(f"{self.name} rolled over!")


my_dog=Dog('willie',6)
print(f"My dog's name is {my_dog.name}.")
print(f"My dog is {my_dog.age} years old.")
my_dog.sit()
my_dog.roll_over()
frst_dog=Dog('lucy',8)
print(f"My dog's name is {frst_dog.name}.")
print(f"My dog is {frst_dog.age} years old.")
frst_dog.sit()
frst_dog.roll_over()


class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    
    def get_descriptive_name(self):
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self, miles):
        self.odometer_reading = miles
        print(f"This car has {self.odometer_reading} miles on it.")
    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, miles):
        self.odometer_reading += miles
        print


# frst instance
my_new_car = Car('audi', 'a4', 2019)
print(my_new_car.get_descriptive_name())
print(my_new_car.odometer_reading)

# Second instance
my_second_car = Car('subaru', 'outback', 2015)
my_second_car.odometer_reading = 23

print(my_second_car.get_descriptive_name())
print(my_second_car.odometer_reading)

my_second_car.update_odometer(78)
my_second_car.increment_odometer(100)
my_second_car.read_odometer(29)


