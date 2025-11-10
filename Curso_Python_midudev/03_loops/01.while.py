#Bucles (while)
#Sirve para repetir un bloque de codigo repetidamente hasta que se cumpla una condicion

print("Bucle while")
contador = 0
while contador <= 5:
    print(contador)
    contador += 1 #es importante para evitar un buclw infinito

#Utilizando la palabra break se puede romper un bucle
print("Bucle while con break")
contador = 0

while True:
    print(contador)
    contador += 1
    if contador == 5:
        break #sale del bucle

#Continue que lo que hace saltar esta iteracion en 
# concreto y continuar con el bucle
print("Bucle continue")

contador = 0
while contador < 10:
    contador +=1
    if contador % 2 == 0:
        continue
    print(contador)

#else, esta condicion cuando se ejecuta? La unica forma de que no se ejecute el else es si hay un break antes de el
print("Bucle while con else: ")
contador = 0
while contador < 5:
    print(contador)
    contador +=1
else:
    print("El bucle ha terminado")


#Ejemplo practico}
#Pedir a un usuario un numero que tiene que ser positivo si no no hace el proceso
numero = -1
while numero < 0:
    numero = int(input("Escribe un numero positivo: "))
    if numero < 0:
        print("El numero debe ser positivo. Intente de nuevo")
print(f"El numero que has introducido es {numero}")

#Ejercicio anterior pero con try except
#El try except lo que hace es capturar errores y ayuda a solucionarlos 
numero = -1
while numero < 0:
    try:
        numero = int(input("Escribe un numero positivo: "))
        if numero < 0:
            print("El numero debe ser positivo. Intente de nuevo")
    except:
        print("Lo que introduces no es un numero")
        
print(f"El numero que has introducido es {numero}")

