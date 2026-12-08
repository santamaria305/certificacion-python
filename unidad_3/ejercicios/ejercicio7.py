"""demuestra como crear,verificar y eliminar un archivo de prueba."""
import os
from tempfile import TemporaryDirectory
# crea una carpeta temporal que se impia al salir del bloque with.
with TemporaryDirectory() as carpeta:
    #construye la ruta de borrrador.txt dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")
    #el modo "x" crea un archivo nuevo y evita sobreescribir uno existente
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion\n")
        #exists() comprueba si la ruta existe  e isfile() si es un archivo 
        print("existe:", os.path.exists(ruta))
        print("es archivo:", os.path.isfile(ruta))

        #el bloque with de opn() ya cerro el archivo. ahora se puede eliminar
        os.remove(ruta)
        print("existe despues:", os.path.exists(ruta))