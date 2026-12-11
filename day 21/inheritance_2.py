class Animal:
    def __init__(self):
        self.no_of_eyes=2
    def breathe(self):
        print("Inhale,Exhale")
class Fish(Animal):
    def __init__(self):
        super().__init__()

    def breathe(self):
        super().breathe()
        print("under water")
    def swim(self):
        print("fish swims under water")

nemo=Fish()
nemo.breathe()
nemo.swim()                            