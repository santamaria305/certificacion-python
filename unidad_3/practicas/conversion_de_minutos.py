minutos = int(input("ingresa el total de minutos:"))
horas = int(minutos/60)
minutos_restantes = minutos % 60
print(f"{horas} hora y {minutos_restantes} minutos")