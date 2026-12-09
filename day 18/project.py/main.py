# import colorgram
import turtle
import random


# rgb_color=[]
# colors = colorgram.extract('day 18/project.py/image.jpg', 10)
# for color in colors:
#     r=color.rgb.r
#     g=color.rgb.g       
#     b=color.rgb.b
#     new_color=(r,g,b)
#     rgb_color.append(new_color)
# print(rgb_color)
rgb_colors=[(233, 233, 232), (237, 232, 234), (231, 233, 238), (225, 233, 228), (207, 160, 83), (55, 88, 129), (144, 91, 41), (138, 27, 47), (221, 207, 106), (133, 176, 202)]
timmy=turtle.Turtle()
timmy.penup()
turtle.colormode(255)
timmy.goto(-200,-200)
timmy.speed("fastest")
timmy.hideturtle()
for i in range(1,101):
    timmy.pendown()
    timmy.dot(20, random.choice(rgb_colors))
    timmy.penup()
    timmy.forward(50)

    if i%10==0:
        timmy.left(90)
        timmy.forward(50)
        timmy.left(90)
        timmy.forward(500)
        timmy.left(180)


screen=turtle.Screen()
screen.exitonclick()
