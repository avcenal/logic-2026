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
* Desarrolla un programa de gestión de ventas que almacena sus datos en un
* archivo .txt.
* - Cada producto se guarda en una línea del arhivo de la siguiente manera:
[nombre_producto], [cantidad_vendida], [precio].
* - Siguiendo ese formato, y mediante terminal, debe permitir añadir, consultar,
actualizar, eliminar productos y salir.
- También debe poseer opciones para calcular la venta total y por producto.
- La opción salir borra el .txt.
"""
def find_duplicated_products(file, product_name):
    duplicated_product = False
    product_file = open(file,"r")
    lines = product_file.readlines()
    product_file.close()

    for line in lines:
        if product_name == line.split(",")[0]:
            duplicated_product= True
    return duplicated_product

def add_product(file:str):
    quantity_sold = 0
    product_price = 0
    product_name = input ("Dime el nombre del producto: ")
    if not find_duplicated_products(file, product_name):
        try:
            quantity_sold = int(input("Ahora la cantidad que se ha vendido: "))
        except ValueError:
            while quantity_sold == 0:
                quantity_sold = int(input("Debes introducir la cifra que se ha vendido de este producto: "))
        
        try:
            product_price = float(input("Y finalmenre el precio al que se ha vendido el producto: "))
        except ValueError:
            while product_price == 0:
                product_price = float(input("Para el precio solo debes introducir solo cifras: "))
        
        with open (file, "a") as products_file:
            products_file.write(f"{product_name}, {quantity_sold}, {product_price} EUR\n")
    else:
        print("El producto ya se ha añadido anteriormente...\n")

def check_products_saved(file):
    products_file = open(file,"r")
    lines = products_file.readlines()
    print(f"Hay un total de {len(lines)-1} productos guardados en el fichero.\n")
    for line in lines:
        print(line)

def delete_product(file):
    product_name = input("Dime el nombre del producto a borrar: ")
    products_file = open(file, "r")
    lines = products_file.readlines()
    products_file.close()
    for line in lines:
        if product_name == line.split(",")[0]:
            lines.pop(lines.index(line))
            products_file = open(file, "w")
            products_file.writelines(lines)
            products_file.close()
            print(f"Producto {product_name} borrado del archivo...\n")
            return
    print(f"Parece que el producto \"{product_name}\" que has introducido no está en el archivo\n")
    return

def update_product(file):
    product_name = input("Especifica el producto a actualizar: ")
    products_file = open(file, "r")
    lines = products_file.readlines()
    products_file.close()
    for line in lines:
        if product_name == line.split(",")[0]:
            quantity_sold = int(input("Confirma las unidades vendidas: "))
            product_price = float(input("Y también confirma el precio unitario del producto: "))
            lines.insert(lines.index(line),f"{product_name}, {quantity_sold}, {product_price} EUR\n")
            lines.pop(lines.index(line))
            products_file = open(file, "w")
            products_file.writelines(lines)
            products_file.close()
            return
    print(f"El producto {product_name} no está en el listado...\n")

def calculate_total_product(file):
    product_name = input("Dime el nombre del producto del que quieres el total: ")
    products_file = open(file, "r")
    lines = products_file.readlines()
    products_file.close()
    for line in lines:
        if product_name == line.split(",")[0]:
            print(f"El total de venta para el producto {product_name} es de {int(line.split(",")[1]) * float(line.split(",")[2].replace(" EUR\n",""))} EUR\n")
            return
    print(f"El producto {product_name} no se encuentra en el listado...\n")
    return

def calculate_full_total(file):
    total = 0.0
    products_file = open(file, "r")
    lines = products_file.readlines()
    products_file.close()
    lines.pop(0)
    for line in lines:
        total += int(line.split(",")[1]) * float(line.split(",")[2].replace(" EUR\n",""))
    print(f"El total de la venta actualmente es de {total} EUR.\n")

print("\n")
print("---------------------------------------------------")
print("Te doy la bienvenida al programa de ventas de avcenal.dev")
print("\n")
option = ""
file = "products.txt"
with open(file, "w+") as products_file:
    products_file.write("PRODUCT NAME, QUANTITY SOLD, SALE PRICE\n")

while option != "S":
    print("¿Qué quieres hacer?\n- Añadir producto (A)\n- Consultar Productos (C)\n- Actualizar Producto (U)\n- Eliminar Producto (E)\n- Calcular venta por producto (P)\n- Calcular venta total (T)\n- Salir (S)\n")
    option = input("Escribe tu opción: ").upper()
    match option:
        case "A":
            add_product(file)
        case "C":
            check_products_saved(file)
        case "U":
            update_product(file)
        case "E":
            delete_product(file)
        case "P":
            calculate_total_product(file)
        case "T":
            calculate_full_total(file)
        case "S":
            remove(file)
            print("Gracias por utilizar este sistema. Hasta pronto.\n")
        case _:
            print("La opción elegida no es válida...\n")