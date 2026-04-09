

a = float(input("ingresa número: "))
b = float(input("ingresa número: "))

suma = lambda a, b: f"la suma es: {a + b}"
resta = lambda a, b: f"la resta es: {a - b}"
multiplicacion = lambda a, b: f"la multiplicacion es: {a * b}"
division = lambda a, b: f"la division es: {a / b}"

print(suma(a,b))
print(resta(a,b))
print(multiplicacion(a,b))
print(division(a,b))

