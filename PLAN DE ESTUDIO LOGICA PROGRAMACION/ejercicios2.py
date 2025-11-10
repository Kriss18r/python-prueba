print("Uso del while con contador")
contador = 0
while contador <= 10:
    print(contador)
    contador += 1

print("Uso del while con contraseña hasta que sea correcta")
password = input("Introduce tu contraseña: ")

while password != "Kristin1234":
    print("Contraseña icorrecta, intentelo de nuevo")
    password = input("Introduce tu contraseña: ")
print("Contraseña correcta, acceso concedido.")

print("Uso de for con rango para tabla de multiplicar del 5")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

print("Suma de números del 1 al 99")
suma = 0
for i in range(1, 100):
    suma += i

print(f"La suma de los números del 1 al 99 es: {suma}")

##contadores y acumuladores
print("Contador de vocales en un texto")
text= input("Introduce un texto: ")

contador = 0

for letra in text:
    if letra.lower() in "aeiou":
        contador += 1

print(f"El número de vocales en el texto es: {contador}")

print("Suma de números introducidos por el usuario hasta que se ingrese 0")
suma = 0
numero = -1

while numero != 0:
    numero = int(input("Introduce un numero (0 para terminar):"))
    suma += numero

print(f"La suma de los números introducidos es: {suma}")


##RETOS

print("Crear menu interactivo")



opcion = int(input("Seleccione una opcion: "))

while opcion != 3:
    print("1. Saludar")
    print("2. Tabla del 6")
    print("3. Salir")
    if opcion == 1:
        nombre = input("Introduce tu nombre: ")
        print(f"Hola {nombre}")
    elif opcion == 2:
        print("Tabla del 6:")
        for i in range(1,11):
            print(f"6 x {i} = {6 * i}")
    else:
        print("Opción no válida, por favor intente de nuevo.")
    opcion = int(input("Seleccione una opcion: "))
print("Gracias por usar el programa. ¡Hasta luego!")


print("Numero secreto")

secret = int(input("Introduce un numero: "))

while secret != 7:
    print("Número incorrecto, inténtalo de nuevo.")
    secret = int(input("Introduce un numero: "))

print("¡Felicidades! Has acertado el número secreto.")


print("Promedio de notas")

calificacion = int(input("¿Cuantas calificaciones quieres ingresar? "))
suma = 0
promedio = suma / calificacion

while calificacion <= 0:
    print("El número de calificaciones debe ser mayor que 0.")
    calificacion = int(input("¿Cuantas calificaciones quieres ingresar? "))

for i in range(calificacion):
    nota = float(input(f"Ingrese la calificación {i + 1}: "))
    suma += nota

print(f"El promedio de las calificaciones es: {promedio:.2f}")


print("Invertir cadena de texto")

text = input("Introduce una cadena de texto: ")

for i in range(len(text) - 1, -1, -1):
    print(text[i], end='')





