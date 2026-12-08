#platilla que reiva nombre edad peso 
plantilla="|nombre|{}|edad|{}|peso|{:.2f}"
nombre="santa maria"
edad=16
peso=55
expresion=plantilla.format(nombre,edad,peso)
print(expresion)