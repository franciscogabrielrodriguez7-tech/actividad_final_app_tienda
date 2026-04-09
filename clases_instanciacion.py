class Recibo:
    def __init__(self, id, nombre, fecha):
        self.id = id
        self.nombre = nombre
        self.fecha = fecha
    def mostrar_recibo(self):
        return f"mi recibo es{self.id,self.nombre,self.fecha}"
    
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def stock_producto(self):
        return f"el stock de {self.nombre} es {self.stock}"
    
mi_recibo = Recibo(1, "Gabriel", "05/04/2026")
mi_producto = Producto("camiseta", "20000", 6)

print(mi_recibo.mostrar_recibo())
print(mi_producto.stock_producto())
