from turtle import Turtle,Screen
screen=Screen()
screen.screensize(800,600)
screen.bgcolor("black")
screen.title("Pong game")
screen.tracer(0)
screen.listen()

paddle=Turtle()
paddle.color("white")
paddle.shape("square")
paddle.shapesize(stretch_wid=5,stretch_len=1)
paddle.penup()
paddle.goto(350,0)

def move_up():
    new_y=paddle.ycor()+20
    paddle.goto(350,new_y)
def move_down():
    new_y=paddle.ycor()-20
    paddle.goto(350,new_y)

screen.onkey(key="Up",fun=move_up)
screen.onkey(key="Down",fun=move_down)

game_on=True
while game_on:
    screen.update()
    




screen.exitonclick()

