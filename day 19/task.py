from turtle import Turtle, Screen
timmy=Turtle()
screen=Screen()

screen.listen()

def move_forward():
    timmy.forward(10)

screen.onkey(key="w", fun=move_forward) 

def move_backward():
    timmy.backward(10)

screen.onkey(key="s",fun=move_backward)

def left():
    timmy.left(10)

screen.onkey(key="a", fun=left) 

def right():
    timmy.right(10)
    
screen.onkey(key="d",fun=right)

def clear():
    timmy.clear()
    timmy.penup()
    timmy.home()
    timmy.pendown()
    
screen.onkey(key="c",fun=clear)    

def circle():
    timmy.circle(10)
screen.onkey(key="space",fun=circle)

       


screen.exitonclick()