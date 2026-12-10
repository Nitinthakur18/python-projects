"""In this code we will learn how to use function as input in python"""
def add(n1,n2):
    return n1+n2
def multiply(n1,n2):
    return n1*n2    
def divide(n1,n2):
    return n1/n2    
def calculate(n1,n2,func):
    return func(n1,n2)
result=calculate(2,3,add)
print(result)