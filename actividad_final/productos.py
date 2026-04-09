from tabulate import tabulate

def ver_productos():
    productos = [
        {"id": 0, "nombre": "Mouse", "precio": 30000, "stock": 4},
        {"id": 1, "nombre": "Laptop", "precio": 300000, "stock": 5},
        {"id": 2, "nombre": "Teclado", "precio": 60000, "stock": 1},
        {"id": 3, "nombre": "Reloj", "precio": 40000, "stock": 6},
    ]
    print(tabulate(productos, headers="keys", tablefmt="fancygrid"))
    
    

