from collections.abc import Iterable

##Incrementar un valor

for i in range(5):
    print(i)

for i in "Python":
    print(i)


##Iterables y Iteradores


lista = [1, 2, 3]
cadena = "Hola"
numero = 123
print(isinstance(lista, Iterable))  # True
print(isinstance(cadena, Iterable))  # True
print(isinstance(numero, Iterable))  # False


lista = [4, 1, 7, 3, 2]
iterador = iter(lista)
print(iterador)  
print(type(iterador))  

##For anidados
lista = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for i in lista:
    print(i)  # Imprime cada sublista

for i in lista:
    for j in i:
        print(j)  # Imprime cada elemento de las sublistas

##Iterar del ultimo al primero

texto = "Python"
for i in texto[::-1]:
    print(i)  # Imprime cada caracter en orden inverso

##Saltar elementos
texto = "Python"
for i in texto[::2]:
    print(i)  # Imprime cada segundo caracter

##Comprension de listas
print(sum(i for i in range(10)))  # Suma de los números del 0 al 9