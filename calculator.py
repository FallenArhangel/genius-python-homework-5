def add(a,b):
    sum = a + b
    return print(sum)

def substruct(a,b):
    return print(a-b)

def multiply(a,b):
    return print(a*b)

def divide(a,b):
    if b != 0:
        return print(a/b)
    else:
        print('You can not divide for zero')
    
a = int(input('take first number: '))
b = int(input('take second number: '))
add(a,b)
substruct(a,b)
multiply(a,b)
divide(a,b)    