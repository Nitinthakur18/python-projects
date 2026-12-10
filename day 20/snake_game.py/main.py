from turtle import distance, Screen
import time
from food import Food
from snake import Snake
from scoreboard import Scoreboard

screen=Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
screen.listen()

snake=Snake()
food=Food()
scoreboard=Scoreboard()

screen.onkey(key="Up",fun=snake.Up)
screen.onkey(key="Right",fun=snake.Right)
screen.onkey(key="Down",fun=snake.Down)
screen.onkey(key="Left",fun=snake.Left)

game_on=True
while game_on:
    screen.update()    
    time.sleep(0.1)

    snake.Move()

    #Detect collision with food
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()
    #detect collision with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        scoreboard.reset_score()
        snake.reset()
    #Detect the collision with tail
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) <10 :
            scoreboard.reset_score()
            snake.reset()

  














screen.exitonclick()