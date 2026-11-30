"""Modify global variable by using global keyword"""

enemies=1
# def create_enemy():
#     global enemies
#     enemies+=1
#     print(f"enemies inside the function:{enemies}")   #2

# create_enemy()
# print(f"enemies outside the function:{enemies}")    #2

"""this is not a good idea so, instead of using global keyword we camn use return statement"""

def create_enemy(enemies):
    print(f"enemies inside the function:{enemies}")
    return enemies+1

enemies=create_enemy(enemies)
print(f"enemies outside the function:{enemies}")