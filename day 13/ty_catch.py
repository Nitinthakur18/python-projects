# age=int(input("Enter your age:"))
# if age>18:
#     print(f"you are {age} so you can drive")
"""This piece pf code will work fine if there will be only int input but will give value error if any person use string to give input """

try:
    age=int(input("Enter your age:"))
except ValueError:
    print("please enter valid input, such as a numerical value like 23.") 
    age=int(input("Enter your age:"))
if age>18:
    print(f"You are {age} so you can drive")