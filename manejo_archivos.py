
with open("archivo_ejemplo.txt", "w") as archivo:
    archivo.write("informacion...")

with open("archivo_ejemplo.txt", "a") as archivo:
    archivo.write("datos... \n otro mensaje...")


