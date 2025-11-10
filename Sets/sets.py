#Set es para datos sin un indice
colors = {"Red", "Blue", "Green"}
print(colors)
#Verificar si un valor esta
print("Red" in colors)
#Añadir un valor nuevo(Este se pondra aleatoriamente ya que no existe un indice)
colors.add("Violet")
print(colors)

#Remover un valor
colors.remove("Red")
print(colors)

#Limpiar los datos completos
colors.clear()
print(colors)
