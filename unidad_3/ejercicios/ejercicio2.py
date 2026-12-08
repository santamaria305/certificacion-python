#guarda el texto "Teclado" en la variable producto.
producto = "teclado"
#declaramo la variable precio y le asignamos 83.30
precio = 83.30
total = precio * 3
#declaramos la variable descuento y le asignamos 0.15
descuento = 0.15
#mostramos el rsultado en pantalla usando f-string y .format()
print(f"{producto}: ${total:.2f}")
#mostramos el resultado en pantalla usandof-string y .format() para el descuento
print("{}: ${:.2f}".format(producto,total))
#mostramos el resultado en pantalla usandof-string y .format() para el descuento
print("descuento:", format(descuento, ".0%"))
#se fdeclara la variable unitario y se le asigna el valor de precio formateado a 2 decimales 
unitario = f"${precio:.2f}"
#se muestra el valor de unitarioen pantalla con un ancho de 9 caracteres , alineando a la derecha 
print(f"unitario: {unitario:>9}")