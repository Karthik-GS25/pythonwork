# 03 isinstance issubclass

class Pets:
    pass

class Dog(Pets):
    pass

dog = Dog()
# issubclass checks classes; isinstance checks an object.
print(issubclass(Dog, Pets))
print(isinstance(dog, Pets))
print(isinstance(dog, Dog))
print(isinstance(True, int))
