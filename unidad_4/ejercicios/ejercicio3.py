texto=input("¿cuantos boletos nececitas")
try:
    cantidad=int(texto)
    print(f"boletos solicitados:{cantidad}")
except ValueError:
    print(f"escribe un numero entero")
print("fin del registro")