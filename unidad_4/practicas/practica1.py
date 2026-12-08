def sumar(a,b):
    return a + b
def restar(a,b):
    return a - b
def multiplicar(a,b):
    return a * b
def division (a,b):
    return a / b
try:
    a=float(input("primer numero: "))
    b=float(input("segundo numero: "))
    print("suma:",sumar(a,b))
    print("restar:",restar(a,b))
    print("multiplicasion:",multiplicar(a,b))
    print("dividision:",division(a,b))
except ValueError:
    print("infresa solo numeros")
except ZeroDivisionError:
    print("error: no puede dividir entre 0")
else:
    print("operaciones realizadas correctamente")
finally:
    print("fin del programa")




    