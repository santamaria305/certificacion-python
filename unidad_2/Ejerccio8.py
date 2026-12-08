def venta(p1,p2,p3):
    neto = p1 + p2 + p3
    return neto 
def calcular_iva(neto):
    iva = neto * 4.8/100
    return iva 
def total_compra(neto,iva):
    total = neto + iva 
    print(f"venta neta:${neto}")
    print(f"iva:${iva}")
    print(f"total de la compra:${total}")
producto1 =float(input("ingresa el precio del producto1:"))
producto2 =float(input("ingresa el precio del producto2:")) 
producto3 =float(input("ingresa el precio del producto3:"))
neto = venta(producto1, producto2, producto3)
iva = calcular_iva(neto)
total_compra(neto,iva)




















