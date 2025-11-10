##
# Funciones
# Bloques de codigo reutilizables y parametrizables para hacer tareas especificas#

"""Definicion de una funcion

def nombre_funcion(parametro1, parametro2):
#docstring
#cuerpo de la funcion
#return valor_retorno #opcional
"""
#Ejemplo de una funcion para imprimir algo en la consola
def saludo():
    print("Hola")

#Ejemplo de una funcion con parametro
def saludar_a(nombre): #parametro
    print(f"Hola {nombre}")
saludar_a("Kristin") #argumento

#El parametro es lo que acepta la funcion
#el argumento es lo que se le pasa a la funcion

#Funciones con mas parametros
def sumar(a, b):
    suma = a + b
    return suma

resultado =sumar(2,3)
print(resultado)

#Documentar las funciones con docstring:
def restar(a, b):
    """Resta dos numeros y devuelve un resultado"""
    return a - b


#Parametros por defecto
def multiplicar(a,b = 2):
    return a * b 
print(multiplicar(2))
print(multiplicar(2, 3))

#Argumentos por posicion
def describir_persona(nombre, edad, sexo):
    print(f"Soy {nombre}, tengo {edad} y me identifico como {sexo}" )

#parametros son posicionales
describir_persona("Kristin", 18, "Mujer")
describir_persona("Mujer", "Kristin", 39)


#Argumentos por clave
#Parametros nombrados
describir_persona(sexo=("Mujer"), nombre=("Kristin"), edad=18)

#Argumentos de longitud de variables
def sumar_numeros(*args):
    suma=0
    for numero in args:
        suma += numero
    return suma

print(sumar_numeros(1,2,3,4,5,6,7,124,12,1,2,424,13))

#Argumentos de clave-valor variable (**kwargs):
def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}:{valor}")
mostrar_informacion_de(nombre="Kristin", edad=18, cargo="Aprendiz SENA")