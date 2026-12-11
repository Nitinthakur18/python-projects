class Animal:
    def __init__(self):
        self.no_of_eyes=2
    def sound(self):
        print("Animal makes sound")    
class Dog(Animal):
    def __init__(self):
        super().__init__()
    def bark(self):
        print("dog barks")

sheru=Dog()
sheru.sound() 
print(sheru.no_of_eyes)             