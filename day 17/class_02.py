class Student():
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.follower=0
        print("object created")

st_1=Student("nitin",12)
print(st_1.name)
print(st_1.id)
st_2=Student("Priti",23)
print(st_2.name)
print(st_2.id)
print(st_1.follower)