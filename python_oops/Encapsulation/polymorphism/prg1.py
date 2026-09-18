class Dog:
    def sound(self):
        print("Bow Bow")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(x):
    x.sound()