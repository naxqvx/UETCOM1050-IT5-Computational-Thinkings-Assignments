class Animal:
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        return "Woof"
class Cat(Animal):
    def speak(self):
        return "Meow"
c = input()
if c == "Dog":
    animal = Dog()
elif c == "Cat":
    animal = Cat()
print(animal.speak())