import turtle
import random
timmy=turtle.Turtle()
turtle.colormode(255)
timmy.speed("fastest")
timmy.penup()
timmy.goto(-200, -200)
rgb_colors=[(233, 233, 232), (237, 232, 234), (231, 233, 238), (225, 233, 228), (207, 160, 83), (55, 88, 129), (144, 91, 41), (138, 27, 47), (221, 207, 106), (133, 176, 202)]
for i in range(10):

    for j in range(10):
        timmy.pendown()
        timmy.dot(20, random.choice(rgb_colors))
        timmy.penup()
        timmy.forward(50)
        
    timmy.left(90)
    timmy.forward(50)
    timmy.left(90)
    timmy.forward(500)
    timmy.left(180)
turtle.Screen().exitonclick()