import turtle
import random
angle=[0,90,180,270]
turtle.colormode(255)

def random_color():
    r=random.randint(1,255)
    g=random.randint(1,255)
    b=random.randint(1,255)
    return (r, g, b)

timmy=turtle.Turtle()
timmy.pensize(15)
timmy.speed("fastest")
for i in range(200):
    timmy.setheading(random.choice(angle))
    timmy.forward(20)
    timmy.color(random_color())
