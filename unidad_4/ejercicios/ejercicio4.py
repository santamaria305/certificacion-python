texto = input("divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("escribe un entero")
except ZeroDivisionError:
    print("el divisor deve ser diferente a 0")