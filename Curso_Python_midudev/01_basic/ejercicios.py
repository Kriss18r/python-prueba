#EJERCICIO 1: Determinar el mayor de dos numeros
#Pedir al usuario que introduzca dos numeros y muestre un mensaje indicando cual es el mayor o si son iguales.

n1=input("Introducza un primer numero")
n2=input("Introducza un segundo numero")

if n1 > n2:
    print(f"El numero mayor es: {n1}")
elif n2 > n1:
    print(f"El numero mayor es: {n2}")
else:
    print("Ambos numeros son iguales")

#EJERCICIO 2: Hacer una calculadora simple
#Pedir al usuario dos numeros y una operacion
#Realizar la operacion y mostrar el resultado (manejar division entre 0)
print("EJERCICIO CALCULADORA")

numero1 = int(input("Introduce el primer numero: "))
numero2 = int(input("Introduce el segundo numero: "))
operacion = input("Introduce la operacion (+,-,*,/): ")

if operacion == "+":
    resultado = numero1 + numero2
    print(f"El resultado es: {resultado}")
elif operacion == "-":
    resultado = numero1 - numero2
    print(f"El resultado es: {resultado}")
elif operacion == "*":
    resultado = numero1 * numero2
    print(f"El resultado es: {resultado}")
elif operacion == "/":
    if numero2 == 0:
        print("El numero no se puede dividir entre 0")
    else:
        resultado = numero1 / numero2
        print(f"El resultado es: {resultado}")
else:
    print("Operacion no valida, use +,-,* o /")

#EJERCICIO 3: Categorizar edades
#Pedir al usuario que introduzca una edad y la clasifique en:
#Bebe (0-2)
#Niño (3-12)
#Adolecente (13-17)
#Adulto (18-64)
#Adulto Mayor (65 o mas)
#

edad = int(input("Introduzca una edad: "))

if edad <= 2:
    print("Bebe")
elif edad >= 3 and edad <= 13:
    print("Niño")
elif edad >= 13 and edad <= 17:
    print("Adolecente")
elif edad >= 18 and edad <= 64:
    print("Adulto")
else:
    print("Adulto Mayor")

#EJERCICIOS CON LISTAS
#EJERCICIO 1
#Dada la siguiente lista
lista1 = ["C", "O", "D", "I", "G", "O", " ", "S", "E", "C", "R", "E", "T", "O"]
#Utilizando slicing y concatenacion, crear una nueva lista que contenga solo el mensaje "secreto"
#slicing
parte1 = lista1[7:10]
parte2 = lista1[10:]
#concatencion
listanueva = parte1 + parte2
print(listanueva)

#EJERCICIO 2
#Crear una lista con los numeros del 1 al 5 
#Añade el numero 6 al final de la lista usando append().
#Inserta el numero 10 en la posicion 2 usando insert().
# Modifica el primer elemento de la lista para que sea 0.

lista =[1,2,3,4,5]
lista.append(6)
lista.insert(2, 10)
lista[0] = 0
print(lista)

#EJERJCICIOS CON WHILE
#EJERCICIO 1: Cuenta atras
#Imprimir los numeros del 10 al 1 usando un bucle while
contador = 10 #Valor inicial
while contador >= 1: #Mientras se cumpla la condicion de que el contador se mayor o igual que uno seguir con el bucle
    print(contador)
    contador -= 1 #forma corta de escribir contador = contador - 1. Va restando 1 en cada vuelta del bucle
print()

#EJERCICIO 2: Suma de numeros pares(while)
# Calcula la suma de los numeros pares entre 1 y 20 (inclusive) usando un bucle while
numero = 2
suma = 0
while numero <= 20:
    suma += numero #sumar el numero actual a la suma
    numero += 2 #sumar de dos en dos

print("La suma de los numero pares entre 1 y 20 es: ", suma)

#EJERCICIO 3: Validacion de contraseña  
# Pedir al usuario que introduzca una contraseña
# La contraseña debe tener al menos 8 caracteres.
# Usa un bucle while para seguir pidiendo la contraseña hasta que cumpla con los requisitos
# Si la contraseña es valida, imprimir "Contraseña valida"#

contraseña = input("Introduzca una contraseña (Minimo 8 caracteres): ")

while len(contraseña) < 8: #Saber cuantos caracteres esta ingresando en la contraseña y si es menor imprime:
    print("Contraseña demasiado corta. Intentalo de nuevo:")
    contraseña = input("Introduce una contraseña (8 caracteres minimo):")
print("Contraseña valida")    
