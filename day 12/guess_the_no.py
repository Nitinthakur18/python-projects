import random
import art
print(art.logo)
print("welcome to number guessing game!")
number=random.randint(1,100)
print(number)

difficulty=input("Choose a difficulty, Type 'easy' or 'hard':")
if difficulty=='easy':
    attempts=10
    print("You have 10 attempts remaining to guess the number.")
elif difficulty=='hard':
    attempts=5
    print("You have 5 attempts remaining to guess the number.")
else:
    print("invalid input:")    
    attempts=0


while attempts>0:
    guess=int(input("Make a guess:"))
    if guess==number:
        print(f"You got it! the ans was {number}") 
        break
    elif guess<number:
        print("Too low") 
    else:
        print("Too high")
    attempts-=1 
    if attempts>0:
        print(f"You have {attempts} left to guess the number")  
if attempts == 0:
    print(f"You've run out of attempts! The answer was {number}.")        





