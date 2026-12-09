import turtle
import random
angle=[0,90,180,270]
colors = ["red", "blue", "green", "purple", "orange", "pink"]
timmy=turtle.Turtle()
timmy.pensize(15)
timmy.speed("fastest")
for i in range(200):
    timmy.setheading(random.choice(angle))
    timmy.forward(20)
    timmy.color(random.choice(colors))
