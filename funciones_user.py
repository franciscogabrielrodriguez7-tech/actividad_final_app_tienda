"""
def informacion_recibo():
    nom = input("ingresa el nombre:")
    tel = int(input("ingresa número de teléfono: "))
    pago = float(input("ingresa el costo a pagar: "))    
    informacion = {"nombre":nom,"telefono":tel,"pago":pago}
    return informacion

def generar_recibo():
    informacion = informacion_recibo()
    i=None
    if i==None:
        i=0
    else:
        i += 1
    recibo = {"id":i}
    recibo.update(informacion)
    print(f"su recibo es {recibo}")
    return recibo
    """

a = float(input("ingresa número: "))
b = float(input("ingresa número: "))

def sumar(a,b):
    return f"resultado suma: {a+b}"

def restar(a,b):
    return f"resultado resta: {a-b}"

def multiplicar(a,b):
    return f"resultado multiplicación: {a*b}"

print(sumar(a,b)) 
print(restar(a,b)) 
print(multiplicar(a,b)) 
