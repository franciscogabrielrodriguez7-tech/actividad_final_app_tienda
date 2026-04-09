import productos as pdt
import pedidos as pds
import historial as hst

def mostrar_menu():
    decision = 0
    while decision != 4:
        print(
            "1. Ver productos" \
            "\n2. Listar mi pedido " \
            "\n3. ver historial de compras" \
            "\n4. Salir"
        )
        decision = int(input("escoge alguna de las opciones anteriores: "))
        match decision:
            case 1:
                pdt.ver_productos()
            case 2:
                pds.listar_pedido()
            case 3:
                hst.ver_historial()
            case 4:
                print("¡esperamos verte pronto!")
            case _:
                print("error: opción inválida")

