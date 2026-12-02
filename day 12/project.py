# Angela Yu's code
import random
import art


EASY_LEVEL_TURNS=10
HARD_LEVEL_TURNS=5
#function to check user's guess against actual ans
def check(user_guess,answer,turns):
    if answer>user_guess:
        print("Too low")
        return turns-1
    elif answer<user_guess:
        print("Too high")
        return turns-1
    else:
        print(f"You got it! The correct number is {answer}")
        return turns

#function to set difficulty
def set_difficulty():
    level=input("Choose a difficulty, Type 'easy' or 'hard':")
    if level=='easy':
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS
def game():   
    print(art.logo)        
    #choosing a random numner between 1 and 100
    print("Welcome to number guessing game!")
    print("I'm thinking of number between 1 to 100")
    

    answer=random.randint(1,100)
    print(answer)
    #choose difficulty
    turns=set_difficulty()
    

    guess=0
    while guess!=answer:
        print(f"You have {turns} attempts remaining to guess the number")
        #let the user to guess the number
        guess=int(input("guess a number:"))
        turns=check(guess,answer,turns)
        if turns==0:
            print("You have run out of guesses ,you lose!")
            return
        elif guess!=answer:
            print("guess again")
game()