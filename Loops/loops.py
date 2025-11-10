#Los bucles son una estructura que permite ejecutar un codigo repetidamente mientras se cumpla una condicion

# #Ejemplo sin un bucle
# comida = ["manzana", "pan", "Queso", "Leche", "Uvas"]

# print(comida[0])
# print(comida[1])
# print(comida[2])
# print(comida[3])

# # #ejemplo com bucle for y condicionales

# # #Lista de alimentos pedir cada alimento, romper el procedimiento y continuar procedimiento
# for comida in comida:
#     if  comida == "Queso":
#         break
#     print("Tienes que comprar esto: ")
#     continue
# print(comida)


# #Mostrar elementos
# #despues del for se puede tomar como definir una nueva variable

# for number in range(1, 8):
#     print(number)

# for letra in ("Hola Mundo"):
#     print(letra)

#Bucle while

count = 4
#Condicional o parecido al if pero volvera a iniciar
while count <= 10:
    #al dejar esta linea siempre sera verdadero asi que el bucle sera infinito
    print(count)
    count = count + 1