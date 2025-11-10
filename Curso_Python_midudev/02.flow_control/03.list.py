#Listas 
#Secuencias mutables de elementos. Pueden contener elementos de diferentes tipos.


#Creacion de listas
print("Creacion de listas")
#print(type(["hola", "mundo"]))
lista1 = [1, 2, 3, 4, 5] #Lista de enteros
lista2 = ["Limon", "Manzana","platanos"] #Lista de cadenas
lista3 = [1, "Hola", True, 4.3] #Lista de tipos mixtos

listavacia = []
matrix = [[1,3],[4,2],[5,2]]

print(lista1)
print(lista2)
print(lista3)
print(listavacia)
print(matrix)

#Acceso por indice
print("Acceso a elementos por indice")
print(lista2[0]) #limon
print(lista2[1]) #manzana
print(lista2[-1]) #platanos
print(lista2[-2]) #manzana

print(matrix[1][0])

#Slicing (rebanado) de listas
# Traer datos especificos, no se trae el ultimo indice
# : significa querer #
print(lista1[1:4])
print(lista1[0:3])
print(lista1[3:])

#devolver una lista o hacer copia
print(lista1[:])

##print(lista1[desde:hasta:paso])
lista1 = [1,2,3,4,5,6,7,8,9,10]
print(lista1[::2]) #para devolver indices pares

#Revertir lista
print(lista1[::-1]) #devolver indices inversos

#Modificar lista
lista1[0] = 20
print(lista1)

#Añadir elementos a la lista
#Hay dos formas de hacerlo
lista1 = [1,2,3]

#forma larga y menos eficiente y esta lo guarda en otro espacio de memoria
lista1 = lista1 + [4,5,6]
print(lista1)

#forma corta y mas eficiente
lista1 +=[7,8,9]
print(lista1)

#Recuperar longitud de una lista
print(len(lista1))