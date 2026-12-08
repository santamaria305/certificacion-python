def factorial(numero):
    if numero < 0:
        raise ValueError("el numero no deve ser negativo")
    elif numero==0:
        return 1
    else:
        return numero*factorial(numero-1)
try:
    factorial(-3)
except ValueError as e:
    print("ocuurio un error")
print(factorial(0))
print(factorial(1))
print(factorial(2))
print(factorial(3))
print(factorial(4))
print(factorial(7))