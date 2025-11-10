def saludar(nombre):
    print(f"Hola {nombre}, ¡bienvenido al programa!")

saludar("Usuario")

def suma(a, b):
    return a + b

resultado = suma(5, 10)
print(f"La suma de 5 y 10 es: {resultado}")

def promedio(lista):
    return sum(lista) / len(lista)
notas = [4.0, 3.5, 5.0]
print(f"El promedio de las notas es: {promedio(notas):.2f}")