import turtle
import random
timmy=turtle.Turtle()
turtle.colormode(255)
timmy.speed("fastest")
def random_color():
    r=random.randint(1,255)
    g=random.randint(1,255)
    b=random.randint(1,255)
    return (r, g, b)    
def draw_spirograph(size_of_gap):
    for i in range(int(360/size_of_gap)):
        timmy.color(random_color())
        timmy.circle(100)
        timmy.setheading(timmy.heading()+size_of_gap)
        timmy.circle(100)

draw_spirograph(5)


screen=turtle.Screen()
screen.exitonclick()    