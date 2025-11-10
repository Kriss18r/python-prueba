demo_list = [1, "Hola", 1.34, True, [1, 2, 3]]
colors = ["red", "blue", "purple", "red"]

numbers_list = list((1,2,3,4))
#print(type(numbers_list))

#r = list(range(1, 10))
#print(r)

#obtener informacion de colors
print(len(colors))
print(colors[1])
print("green" in colors)

print(colors)

#cambiar un dato

colors[1] ="yellow"
print(colors)

#añadir un solo elemento
colors.append("green")
print(colors)

#añadir varios elementos
colors.extend(["violet", "orange"])
print(colors)

#añadir un nuevo elemento desde una posicion especifica
colors.insert(-1, "bronw")
colors.insert(len(colors),"pink")

print(colors)

colors.pop()
print(colors)

colors.remove("orange")
print(colors)

#limpiar todo
#colors.clear()
#print(colors)


#ordenar
#ordenar alfabeticamente
colors.sort()
print(colors)

#ordenar al reves pero alfabeticamente
colors.sort(reverse=True)
print(colors)

#obtener indice de colores
print(colors.index("red"))

#contar elementos
print(colors.count("red"))
