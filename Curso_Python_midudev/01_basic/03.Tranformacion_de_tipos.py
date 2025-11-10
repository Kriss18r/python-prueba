##Casting de tipos
#Transformar un tipo de valor a otro

print("Conversion de tipos:")
#Conversion asi: 
print(type(int("100")))
#Ejercicio de conversion 1
#String a int
print(int("100") + 2)
#Int a String
print("100" + str(2))
#Solo elimina lo que esta despues del punto mas no es redondear
print(int(2.5))
#Para redondear
#Redondea al par mas cercano
print(round(3.5))

#String a Float
print(float("10.17277"))
#Float a int
print(int(3.1222))
#Int a Bool
print(bool(1))
print(bool(0))
print(bool(-1))
#String a Bool
print(bool(""))
print(bool(" "))
print(bool("Hola mundo"))

#Conversiones denegadas
# print(int("Hola Mundo"))
