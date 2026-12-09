import turtle
import random
colors = ["red","green","blue","yellow","orange","purple","pink","black","white","brown","cyan","magenta","gray"]
timmy=turtle.Turtle()

for i in range(3,11):
    angle=360/i
    for j in range(i):
        timmy.color(random.choice(colors))
        timmy.forward(100)
        timmy.right(angle)



# for i in range(3):
#     timmy.forward(100)
#     timmy.right(120)
# for i in range(4):
#     timmy.forward(100)
#     timmy.right(90)
# for i in range(5):
#     timmy.forward(100)
#     timmy.right(72)
# for i in range(6):
#     timmy.forward(100)
#     timmy.right(60) 
# for i in range(7):
#     timmy.forward(100)
#     timmy.right(51.43)
# for i in range(8):
#     timmy.forward(100)
#     timmy.right(45)
# for i in range(9):
#     timmy.forward(100)
#     timmy.right(40) 
# for i in range(10):
#     timmy.forward(100)
#     timmy.right(36)
                   


turtle.Screen().exitonclick()    