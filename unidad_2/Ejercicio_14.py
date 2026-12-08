def mostrar_pares(numeros):
    for numero in numeros:
        if numero %2==0:
            print(numero)
    print("numeros pares")
#recuerda que la funcion se llama fuera de su definicion
mostrar_pares([2,4,6,5,7])