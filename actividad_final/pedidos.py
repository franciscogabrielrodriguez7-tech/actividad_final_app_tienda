import historial as hst
import menu
import tabulate
import productos as pdt

pedido =[
    {"id": 0, "nombre": "Mouse", "precio": 30000, "stock": 2},
    {"id": 1, "nombre": "Teclado", "precio": 50000, "stock": 1}
    ]

def listar_pedido():
    if not pedido:
        print("pedido vacío")
    else:
        print("pedido: ")
        for p in pedido:
            print(tabulate(p, headers="keys", tablefmt="fancygrid"))
            return pedido
    try:
        n = input("¿Desea agregar productos a su pedido? (si/no): ")
        if n == "si":
            pdt.ver_productos()
        elif n == "no":
            menu.mostrar_menu()
    except KeyboardInterrupt:
        print("\nError, valor inválido")
    hst.guardar_historial()

def ver_pedido():
    print("pedido: ")
    return pedido
    