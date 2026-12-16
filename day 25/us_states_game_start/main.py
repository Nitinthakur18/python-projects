import turtle
import pandas as pd

screen=turtle.Screen()
screen.title("US state game")

image="day 25/us_states_game_start/blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# answer_state=screen.textinput(title="Guess the state",prompt="What's another state name?")

state_data=pd.read_csv("day 25/us_states_game_start/50_states.csv")
state_list=list(state_data["state"])

guessed_states=[]

writer=turtle.Turtle()
writer.hideturtle()
writer.penup()

game_on=True
while game_on:
    answer_state=screen.textinput(title=f"{len(guessed_states)}/50 states correct",prompt="What's another state name?")
    answer_state=answer_state.title()
    if answer_state =="Exit":
        missing_state=[state for state in state_list if state not in guessed_states]
        #missing_state=[]
        # for state in state_list:
        #     if state not in guessed_states:
        #         missing_state.append(state)

        new_data=pd.DataFrame(missing_state)
        new_data.to_csv("states_to_learn.csv",index=False)
        break
    
    if answer_state in state_list:
        guessed_states.append(answer_state)
        state_row=state_data[state_data["state"]==answer_state]
        x=int(state_row["x"].iloc[0])
        y=int(state_row["y"].iloc[0])

        writer.goto(x,y)
        writer.write(answer_state)
    if len(guessed_states) == 50:
        game_on = False    



screen.exitonclick()