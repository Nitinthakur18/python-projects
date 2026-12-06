# My code
import art
import random
import data

count=len(data.items)
score=0

print(art.logo)
choice_1=random.randint(0,count-1)



def compare(choice_1,choice_2):
    followers_A=data.items[choice_1]["follower_count"]
    followers_B=data.items[choice_2]["follower_count"]
    if followers_A>followers_B:
        return 'A'
    
    elif followers_A==followers_B:
        return 'A'
    else:
        return 'B' 

game_over=False    
while not game_over:

    choice_2=random.randint(0,count-1)
    while choice_1==choice_2:
        choice_2=random.randint(0,count-1)

    print(f"Compare A:{data.items[choice_1]['name']}, a {data.items[choice_1]['description']}, from {data.items[choice_1]['country']}")
    print(art.vs)
    print(f"Against B:{data.items[choice_2]['name']}, a {data.items[choice_2]['description']}, from {data.items[choice_2]['country']}")
    

    choice=input("Who has more followers? Type 'A' or 'B':").upper()
    if choice==compare(choice_1,choice_2):
        score+=1
        print(f"you are right,current score is {score}")
        choice_1=choice_2
    else:
        print("you are wrong ")  
        print(f"Your final score is: {score}")
        game_over=True  
