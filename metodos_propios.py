class Calculadora:
    def __init__(self):
        pass
    
    def sumar(self, a, b):
        return f"la suma es: {a + b}"
    
    def restar(self, a, b):
        return f"la resta es: {a - b}"

    def multiplicar(self, a, b):
        return f"la multiplicacion es: {a * b}"

    def dividir(self, a, b):
        return f"la división es: {a / b}"
    

operacion = Calculadora()


print(operacion.sumar(2,4))
print(operacion.restar(2,4))
print(operacion.multiplicar(2,4))
print(operacion.dividir(2,4))

