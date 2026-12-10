import turtle
import random
is_race_on=False

screen=turtle.Screen()
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make your bet", prompt="Which turtle will win the race? enter a color:")

y_loc=[-100,-50,0,50,100]
colors=["red","blue","green","orange","purple"]
new_turtles=[]

for i in range(5):
    new_turtle=turtle.Turtle()
    new_turtle.penup()
    new_turtle.color(colors[i])
    new_turtle.shape("turtle")
    new_turtle.goto(-220,y_loc[i])
    new_turtles.append(new_turtle)

if user_bet:
    is_race_on=True

while is_race_on:
    for turtle in new_turtles:
        if turtle.xcor()>230:
            is_race_on=False
            winning_color=turtle.pencolor()
            if winning_color==user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
        turtle_distance=random.randint(0,10)
        turtle.forward(turtle_distance)

screen.exitonclick()

# timmy_1.penup()
# timmy_1.color("red")
# timmy_1.shape("turtle")
# timmy_1.goto(-220,-100)

# timmy_2=turtle.Turtle()
# timmy_2.penup()
# timmy_2.color("blue")   
# timmy_2.shape("turtle")         
# timmy_2.goto(-220,-50)

# timmy_3=turtle.Turtle()
# timmy_3.penup()
# timmy_3.color("green")
# timmy_3.shape("turtle")
# timmy_3.goto(-220,0)

# timmy_4=turtle.Turtle()
# timmy_4.penup()
# timmy_4.color("orange")
# timmy_4.shape("turtle") 
# timmy_4.goto(-220,50)

# timmy_5=turtle.Turtle()
# timmy_5.penup()
# timmy_5.color("purple")
# timmy_5.shape("turtle") 
# timmy_5.goto(-220,100)
