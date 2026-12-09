import turtle 
timmy=turtle.Turtle()
for i in range(15):
    timmy.forward(10)
    timmy.penup()
    timmy.forward(10)
    timmy.pendown()

screen=turtle.Screen()
screen.exitonclick()