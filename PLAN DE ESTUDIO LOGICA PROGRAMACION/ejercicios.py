##EJERCICIOS DE PROGRAMACION

#Condicionales

##Ejercicio 1: Verificar si un numero es par o impar

print("Ejercicio 1: Verificar si un numero es par o impar")
numero = int(input("Ingrese un numero: "))

if numero % 2 == 0:
    print("El numero es par")
else: 
    print("El numero es impar")

##Ejercicio 2: Verificar si una persona puede votar
print("Ejercicio 2: Verificar si una persona puede votar")
edad = int(input("Ingrese su edad: "))

if edad >= 18:
    print("Usted puede votar")
else:
    print("Usted no puede votar")

#Ejercicio 3: Clasificacion de notas
print("Ejercicio 3: Clasificacion de notas")
nota = float(input("Ingrese su nota del 1 al 5: "))

if nota >=4.5:
    print("Usted tiene una nota excelente")
elif nota >= 3.5:
    print("Usted tiene una nota buena")
elif nota >= 2.5:
    print("Usted tiene una nota regular")
elif nota >= 1.5:
    print("Usted tiene una nota mala")
else:
    print("Usted tiene una nota muy mala")

##Ejercicio 4: Verificar la contraseña

print("Ejercicio 4: Verificar la contraseña")
password = input("Ingrese su contraseña: ")

if password == "1234":
    print("Contraseña correcta")
else:
    print("Contraseña incorrecta")



##Ejercicio final: 
# 1. Calculadora de edades
print("Ejercicio final: Calculadora de edades")
edad = int(input("Ingrese su edad: " ))

if edad < 0:
    print("Edad no valida")
else:
    if edad < 18: 
        print("Usted es un menor de edad")
    elif edad >= 18 and edad < 60:
        print("Usted es un adulto")
    else:
        print("Usted es un adulto mayor")

##Validacion de inicio de sesion
print("Ejercicio final: Validacion de inicio de sesion")
user = input("Ingrese su usuario: ")
password = input("Ingrese su contraseña: ")

if user == "Kristin" and password == "1234":
    print("Inicio de sesion exitoso")
else:
    print("Usuario o contraseña incorrectos")


##3. Comparador de tres numeros
print("Ejercicio final: Comparador de tres numeros")

num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))
num3 = int(input("Ingrese el tercer numero: "))

if num1 > num2 and num1 > num3:
    ##numero mayor
    print(f"El numero mayor es {num1}")
elif num2 > num1 and num2 > num3:
    print(f"El numero mayor es {num2}")
elif num3 > num1 and num3 > num2:
    print(f"El numero mayor es {num3}")
    ##numero mayor y iguales
elif num1 == num2 and num1 > num3:
    print(f"El numero mayor es {num1}, {num2} son iguales")
elif num2 == num3 and num2 > num1:
    print(f"El numero mayor es {num2}, {num3} son iguales")
elif num1 == num3 and num1 > num2:
    print(f"El numero mayor es {num1}, {num3} son iguales")
    ##numero mayor y todos iguales
elif num1 == num2 and num2 == num3:
    print(f"Todos los numeros son iguales: {num1}, {num2}, {num3}")