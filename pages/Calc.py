def plus(a,b):
 return a+b

def minus(a,b):
 return a-b

def umnozh(a,b):
 return a*b

def razdel(a,b):
 if b == 0:
    raise ZeroDivisionError("Деление на ноль")
 return a / b 
