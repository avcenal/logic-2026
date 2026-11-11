"""
* IMPORTANTE: Sólo debes subir el fichero de código como parte del ejercicio.
* EJERCICIO:
* Desarrolla un programa capaz de crear un archivo que se llame como
* tu usuario de GitHub y tenga la extensión .txt.
* Añade varias líneas en ese fichero:
* - Tu nombre.
* - Edad.
* - Lenguaje de programación favorito.
* Imprime el contenido.
* Borra el fichero.
"""
from os import remove

full_name = "Alex Valderrama"
age = 42
language = "Python"

with open ("avcenal.txt","w+") as text_file:
    text_file.write(f"{full_name}\n{age}\n{language}")

"""text_file = open ("avcenal.txt","r") #opción sin "with"
lines = text_file.readlines()
for line in lines:
    print(line)
text_file.close()""" #en este caso es necesario cerrar el fichero

with open ("avcenal.txt","r") as text_file:
    for line in text_file.readlines():
        print(line)

remove("avcenal.txt")

"""
* DIFICULTAD EXTRA (opcional):
* Desarrolla un programa de gestión de ventas que almacena
sus datos
en un
* archivo .txt.
* - Cada producto se guarda en una línea del arhivo de la siguiente manera:
[nombre_producto], [cantidad_vendida], [precio].
* - Siguiendo ese formato, y mediante terminal, debe permitir añadir, consultar,
actualizar, eliminar productos y salir.
- También debe poseer opciones para calcular la venta total y por producto.
- La opción salir borra el .txt.
"""