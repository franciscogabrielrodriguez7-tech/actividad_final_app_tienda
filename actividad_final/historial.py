import pedidos as pds

def guardar_historial():
    with open("historial.txt", "w") as archivo:
        archivo.write(f"pedidos: \n{pds.ver_pedido()}")

def ver_historial():
    with open("historial.txt", "r") as archivo:
        print(archivo.read())

guardar_historial()