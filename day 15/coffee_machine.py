resources={
    "milk":500,
    "water":1000,
    "coffee":100,
    "money":0
}
is_on=True

def process_coins():
    quarters=int(input("How many quarters?"))
    pennies=int(input("How many pennies?"))
    nickles=int(input("How many nickles?"))
    dimes=int(input("How many dimes?"))
    total=(0.25*quarters+0.10*dimes+0.01*pennies+0.05*nickles)
    return total

def latte():
    total=process_coins()
    if total>=2.5:
        if resources["water"]>=200 and resources["coffee"]>=24 and resources["milk"]>=150:
            resources["water"] -= 200
            resources["coffee"] -= 24
            resources["milk"] -= 150
            resources["money"] += 2.5
            print(f"Here is your ${total-2.5:.2f} change")
            print("Here is your latte, Enjoy!! ")
        else:
            print("not enough resources. Money refunded")    
    else:
        print("That's not enough money. Money refunded")    
def cappuccino():
    total=process_coins()
    if total>=3.5:
        if resources["water"]>=250 and resources["milk"]>=100 and resources["coffee"]>=24:
            resources["water"] -= 250
            resources["coffee"] -= 24
            resources["milk"] -= 100
            resources["money"] += 3.5
            print(f"Here is your ${total-3.5:.2f} change")
            print("Here is your cappuccino, Enjoy!! ")
        else:
            print("not enough resources. Money refunded")
    else:
        print("That's not enough money. Money refunded")        
def espresso():
    total=process_coins()
    if total>=1.5:
        if resources["water"]>=50 and resources["coffee"]>=18:
            resources["water"]-=50
            resources["coffee"]-=18
            resources["money"]+=1.5
            print(f"Here is your ${total-1.5:.2f} change")
            print("Here is your Espresso, Enjoy!! ")
        else:
            print("not enough resources. Money refunded")    
    else:
        print("That's not enough money. Money refunded")     
def Report():
    return f"""Water: {resources['water']}ml
Milk: {resources['milk']}ml
Coffee: {resources['coffee']}g
Money: ${resources['money']}"""
while is_on: 
    choice = input("What would you like? (espresso/latte/cappuccino):").lower()
    if choice=="off":
        is_on=False
    elif choice=="report":
        print(Report())
    elif choice=="latte":
        latte()
    elif choice=="cappuccino":
        cappuccino()
    elif choice=="espresso":
        espresso()    
    else:
        print("Please enter valid choice")    