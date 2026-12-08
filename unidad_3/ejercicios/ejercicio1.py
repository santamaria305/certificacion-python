#solicitamos el dato cliente 
cliente=input("nombre:")
#solicitamos el dato cantidad
cantidad=int(input("cantidad:"))
#solicitamos el dato precio
precio=float(input("precio:"))
#calcular total
total=(cantidad*precio) #puede ser con parentesis o sin parentesis
#mostrar el total
print(f"el total de tu compra es:{total}")