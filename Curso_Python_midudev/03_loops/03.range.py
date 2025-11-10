#Range
#
# Permite crear una secuencia de numeros. Puede ser util para for pero tambien para mas cosas #

print("Range()")

#Generear una secuencia de numeros del 0 al 9
for num in range(10):
    print(num)

#Range (inicio, fin)
for num in range(5,10):
    print(num)

#Range(inicio, fin, paso)
for num in range(0,10,2):
    print(num)

#numeros negativos
for num in range(-5,0):
    print(num)

#Decrementar
for num in range(10, 0, -1):
    print(num)

#Crear una lista con range:
nums = range(10)
list_of_nums = list(nums)
print(list_of_nums) 

#Hacer algo repetitivo
for _ in range(5):
    print("Hacer 5 veces: ")