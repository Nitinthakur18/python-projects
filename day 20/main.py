from turtle import Turtle, Screen
import time

screen=Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
segments=[]
x_loc=[0,-20,-40]
for i in x_loc:
    snake=Turtle()
    snake.shape("square")
    snake.color("white")
    snake.penup()
    snake.goto(i,0)
    segments.append(snake)

game_on=True
while game_on:
    screen.update()    
    time.sleep(0.1)

    for seg in range(len(segments)-1,0,-1):
        new_x=segments[seg-1].xcor()
        new_y=segments[seg-1].ycor()
        segments[seg].goto(new_x,new_y)
    segments[0].forward(20)
  
