#
# Listas Metodos
# Los metodos mas importantes para trabajar con listas#

lista1 = [1,2,3,4,5]

#Añadir o insertar elementos a la lista

lista1.append(6) #añande un elemtento al final
print(lista1)

lista1.insert(1, 8 ) #inserta un elemento en la posicion que le indiquemos como primer argumento
print(lista1)

lista1.extend([10, 18])#agrega elementos al final de la lista
print(lista1)

#Eliminar elementos de la lista
lista1.remove(8) #Elimininar la primera accion de la cadena de numero o texto del parametro dado
print(lista1)

ultimato = lista1.pop(-1) #eliminar el ultimo elemento de la lista y ademas te lo devuelve
print(ultimato)
print(lista1)

lista1.pop(1) #Eliminar el segundo elemento de la lista
print(lista1)

#Eliminar con delete
del lista1[-1]
print(lista1)

lista1.clear() #Eliminar todos los elementos de la lista
print(lista1)

#Eliminar un rango de elementos
lista1 = ["panda","perro","caballo","gato"]
del lista1[1:3]
print(lista1)

#Mas metodos utiles

print("Ordenar listas modificando la original")
numbers = [2,192,6,8,45,12,102]
numbers.sort() #Ordenar los elementos de la lista
print(numbers)

print("Ordenar listas creando una nueva lista")
numbers = [2,192,6,8,45,12,102]
sorted_numbers =sorted(numbers)
print(sorted_numbers)
print(numbers)

print("Ordenar la lista de cadenas de texto (todo minuscula)")
frutas = ["manzana", "pera", "limon", "manzana", "pera", "limon"]
sorted_frutas =sorted(frutas)
print(sorted_frutas)

print("Ordenar la lista de cadenas de texto (mezcla mayuscula y minuscula)")
frutas = ["manzana", "Pera", "Limon", "Manzana", "pera", "limon"]
frutas.sort(key=str.lower)
print(frutas)

#Mas metodos utiles

animales=["oso","koala","perro","perro","perro",]
print(len(animales)) #Tamaño de las listas = 3
print(animales.count("perro")) #Cuantas veces aparece el elemento
print("panda" in animales) #Comprueba si hay un elemento en la lista, estos dara True o False