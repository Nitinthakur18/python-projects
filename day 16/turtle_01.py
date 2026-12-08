"""This is an example to how to create an object use its attributes from blueprint of class, here class is turtle"""
from turtle import Turtle, Screen

timmy=Turtle()
print(timmy)
timmy.shape("turtle")
timmy.color("cyan")
timmy.forward(100)
timmy.left(100)
timmy.forward(100)
timmy.right(100)

my_screen=Screen()
print(my_screen.canvheight)
my_screen.exitonclick()