"""Listen for events and respond accordingly"""
from turtle import Turtle, Screen
timmy=Turtle()
screen=Screen()
screen.listen()

def move_forward():
    timmy.forward(100)
screen.onkey(key="space",fun=move_forward)
screen.exitonclick()