"""eliminar un borrador y avisar si el archivo no existe"""
import os #permite eliminar un archivo con os .remove ()
try:
    #buscar el archivo en la carpeta de trabajo e intentar eliminar 
    os.remove("asistentes.txt")
except FileExistsError:
    #si pyton no encuentra el archivo muestra este aviso
    print("El archivo ya no existe")