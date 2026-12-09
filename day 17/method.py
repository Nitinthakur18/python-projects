class Student():
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.follower=0
        self.following=0
    def follow(self,user):
        user.follower+=1
        self.following+=1


st_1=Student("nitin",12)

st_2=Student("Priti",23)
st_1.follow(st_2)
print(st_1.follower)
print(st_1.following)

print(st_2.follower)
print(st_2.following)
