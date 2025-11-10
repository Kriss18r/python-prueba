##Saludo basico
def saludar(nombre):
    print(f"Hola {nombre}")

saludar("Usuario")

#Promedio de notas

def promedio(nt1, nt2, nt3):
    return (nt1 + nt2 + nt3) / 3

notas = [4.0, 3.5, 5.0]
print(f"El promedio de las notas es: {promedio(*notas):.2f}")


##Trabajo con listas

nombres = ["Juan", "Ana", "Pedro"]

for nombre in nombres:
    print(f"Hola {nombre}")

##Suma de todos los numeros de una lista

numeros = [1, 2, 3, 4, 5]

suma = 0
for numero in numeros:
    suma += numero
 
print(f"La suma de los números es: {suma}")

#Procesan listas

def obtener_promedio(lista_notas):
    suma = sum(lista_notas)
    return suma / len(lista_notas)

notas = [4.5, 3.0, 5.0, 2.5]
prom = obtener_promedio(notas)
print(f"El promedio de las notas es: {prom:.2f}")


##RETOS FINALES

print("Promedio con funcion y lista")

notas = input("¿Cuantas notas va a ingresar?: ")
lista = input("Ingrese las calificaciones separadas por comas: " ).split(',')
lista = [float(nota) for nota in lista]

def calcular_promedio(lista):
    suma = sum(lista)
    return suma / len(lista)

promedio = calcular_promedio(lista)
print(f"El promedio de las notas es: {promedio:.2f}")


##Buscar numero en lista

numeros = [23, 12, 45, 67, 89, 34]

valor = int(input("Ingrese un número a buscar en la lista: "))

def buscar_numero(lista, valor):
    if valor in lista:
        return f"El número {valor} se encuentra en la lista."
    else:
        return f"El número {valor} no se encuentra en la lista."
    
resultado = buscar_numero(numeros, valor)
print(resultado)

##Calcular estadisticas de una lista

numero = int(input("Ingrese la cantidad de números a procesar: "))
lista_numeros = []
for i in range(numero):
    num = float(input(f"Ingrese el número {i + 1}: "))
    lista_numeros.append(num)

def calcular_estadisticas(lista):
    suma = sum(lista)
    promedio = suma / len(lista)
    minimo = min(lista)
    maximo = max(lista)
    return suma, promedio, minimo, maximo
suma, promedio, minimo, maximo = calcular_estadisticas(lista_numeros)
print(f"Suma: {suma}, Promedio: {promedio:.2f}, Mínimo: {minimo}, Máximo: {maximo}")

#Elememtos mayores a un numero

def contar_mayores(lista, limite):
    contador = 0
    for numero in lista:
        if numero > limite:
            contador += 1
    return contador

numeros = []

print("Ingrese 8 numeros:")
for i in range(8):
    num = float(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

limite = int(input("Ingrese el límite: "))

resultado = contar_mayores(numeros, limite)
print(f"Cantidad de números mayores a {limite}: {resultado}")


##Estadisticas de una lista

def estadisticas(lista):
    promedio = sum(lista) / len(lista)
    minimo = min(lista)
    maximo = max(lista)
    return promedio, minimo, maximo
numeros = []
print("Ingrese 5 números:")
for i in range(5):
    num = float(input(f"Ingrese el número {i + 1}: "))
    numeros.append(num)

promedio, minimo, maximo = estadisticas(numeros)
print(f"Promedio: {promedio:.2f}, Mínimo: {minimo}, Máximo: {maximo}")
