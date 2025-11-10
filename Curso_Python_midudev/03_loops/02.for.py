#
# Bucle for
# Permite ejecutar un bloque de codigo repetidamente mientras itera un iterable o una lista
# Sintaxis mucho mas clara #

print("Bucle for:")

#Iterar una lista

frutas = ["manzana", "pera", "mandarina"]
for fruta in frutas:
    print(fruta)

#Iterar sore cualquier cosa que sea iterable

cadena = "Kristin"
for caracter in cadena:
    print(caracter)

#enumerate()
#Permite iterar sobre los elementos de un iterable y devolver un indice y un elemento
#Para ejecutar se da el indice y despues el valor, no importa el nombre que le demos

frutas = ["manzana", "pera", "mandarina"]
for index, fruta in enumerate(frutas):
    print(f"El indice es {index} y la fruta es {fruta}")

#bucles anidados
#Es decir meter uno dentro del otro
letras = ["a", "b", "c"]
numeros = [1,2,3]

for letra in letras:
    for numero in numeros:
        print(f"{letra}{numero}")

##Python tutor

#break 
animales = ["perro", "caballo", "raton", "Vaca", "Loro", "Paloma"]
for indice, animal in enumerate(animales):
    print(animal)
    if animal == "Loro":
        print(f"El {animal} esta escondido en el indice {indice}")
        break;

#Continue

animales = ["perro", "caballo", "raton", "Vaca", "Loro", "Paloma"]
for indice, animal in enumerate(animales):
    if animal == "Loro":
        continue #saltar a la siguiente iteracion
    print(animal)

#Compresion de listas(list comprehension)
#Sirve para hacer en UNA linea el bucle del for
animales = ["perro", "caballo", "raton", "Vaca", "Loro", "Paloma"]
animales_mayus = [animal.upper() for animal in animales ]
print(animales_mayus)

#Ejercicio practico: 
#Muestra los numeros pares de una lista ##

pares = [num for num in [1,2,3,4,5,6] if num % 2 ==0]
print(pares)

