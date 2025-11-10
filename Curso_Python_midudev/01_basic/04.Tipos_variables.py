#Tipos de variables
#Las variables sirven para guardar datos en memoria
#para asignar una variable se pone:

my_name = "Kristin"
print(my_name)

#Las variables se pueden reasignar en tiempo de ejecucion y su valor se puede cambiar

age = 32
print(age)

age = 39
print(age)

#Tipado dinamico: el tipo de dato se determina en tiempo de ejecucion, no se tiene que declarar explicitamente

name= "Roberto"
print(type(name))

name = 32
print(type(name))

#Tipado Fuerte: Python no realiza conversion de tipo automatico
#f-string(literal cadena de formato)
print(f"Hola {my_name},Tengo {age + 2} años")

#Forma no recomendada de asignar variables
# name, age, city = "Kristin", 32, "Bogota"

#Convesiones de variables
mi_nombre_de_variable = "ok" #Snake_case
nombre = "ok"

MiNombreDeVariable = "ko" #PascalCase
minombredevariable = "ko" #todojunto

bookName = "El principito" #Camel Case

#Una constante es un valor que no cambia, pero en python se puede simular
MI_CONSTANTE = 23.2 #UPPER-CASE : Constantes

#Palabras reservadas
# True = False

#Se le comenta a el codigo pero en tiempo de ejecucion se saltara

is_user_logged_in : bool = True
print(is_user_logged_in)
