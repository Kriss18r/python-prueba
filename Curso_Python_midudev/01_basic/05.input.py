#La funcion input() permite obtener datos del usuario a traves de la consola
#Salto de linea /n
nombre = input("Hola como te llamas \n")
#Concatenar
print(f"Bienvenida {nombre}, encantado de conocerte")

age = input("Cuantos años tienes? \n")
age = int(age)
print(f"Tienes {age + 6} años")

#Obtener varios valores a la vez
print("Obtener multiples valores a la vez")
#El split separa la cadena de texto
country, ciudad = input("En que pais y ciudad vives?\n").split()
print(f"Vives en {country},{ciudad}")