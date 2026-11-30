"""if we create a new variable in block statement like if , else if amd nested if else then we can acces that variabe outside the block and this is also valid for loops like for loop, while loop, and do while loop"""

"""but if we create a new variable inside the function then that variable can't be acces outside that function"""

enemy=3
enemies=["skeleton","zombies","alien"]
def cerate_enemy():
    if enemy<5:
        new_enemy=enemies[0]
    print(new_enemy) 

cerate_enemy()    
# print(new_enemy) 