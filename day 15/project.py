Menu={
    "espresso":{
        "ingredients":{
            "water":50,
            "coffee":18
        },
        "cost":1.5,
    },
    "latte":{
        "ingredients":{
            "water":250,
            "coffee":24,
            "milk":150
        },
        "cost":2.5,
    },
    "cappuccino":{
        "ingredients":{
            "water":200,
            "coffee":24,
            "milk":100
        },
        "cost":3.5,
    }
}
profit=0
resources={
    "water":500,
    "milk":300,
    "coffee":100,
}

def is_resource_sufficient(order_ingredients):
    """Returns true if order can be made and false if insufficient resources"""
    for item in order_ingredients:
        if order_ingredients[item]>resources[item]:
            print(f"sorry not enough {item}")
            return False
        
    return True
def process_coins():
    """returns the totalcalculated from the coins inserted"""
    quarters=int(input("How many quarters?"))
    pennies=int(input("How many pennies?"))
    nickles=int(input("How many nickles?"))
    dimes=int(input("How many dimes?"))
    total=(0.25*quarters+0.10*dimes+0.01*pennies+0.05*nickles)
    return total  

def is_transaction_succesful(money_received,cost_of_item):
    """Returns true when payment is accepted and false if not"""
    if money_received>=cost_of_item:
        change=round(money_received-cost_of_item,2)
        print(f"Here is ${change} in change.")
        global profit
        profit+=cost_of_item
        return True 
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False    

def make_coffee(drink_name,order_ingredients):
    """deduct the required ingredients from the resources"""
    for item in order_ingredients:
        resources[item]-=order_ingredients[item]
    print(f"Here is your ☕{drink_name}")
is_on=True
while is_on:
    choice=input("what would you like? (espressp/latte/cappuccino):")
    if choice=="off":
        is_on=False
    elif choice=="report":
        print(f"water:{resources['water']}")
        print(f"milk:{resources['milk']}")
        print(f"coffee:{resources['coffee']}")
        print(f"profit:${profit}")
    else:
        drink=Menu[choice]
        if is_resource_sufficient(drink['ingredients']):
            payment=process_coins()
            if is_transaction_succesful(payment,drink["cost"]):
                make_coffee(choice,drink["ingredients"])
