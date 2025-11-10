#Sentencias Condicionales (if, else, elif)
#Permiten ejecutar bloques de codigo solo si se cumplen ciertas condiciones.

#SENTENCIA CON SOLO IF
print("Sentencia simple condicional")

edad = 15

if edad >= 18:
    print("Eres mayor de edad")

#SENTENCIA CON ELSE IF
print("Sentencia con else")

if edad < 18:
    print("Eres menor de edad")
else: 
    print("Eres mayor de edad")

#SENTENCIA ELIF
print("Sentencia condicional con elif")
nota = 7
if nota >= 9:
    print("Sobresaliente")
elif nota >= 7: 
    print("Notable")
elif nota >= 5:
    print("Aprobado")
else:
    print("Reprobado")

#Operadores logicos
#and
#or
#not

print("Condiciones multiples")
edad = 25
tiene_carnet= True

#El operador and revisa que todas las condiciones se cumplan
#OPERADOR AND
if edad >= 18 and tiene_carnet:
    print("Puede conducir")
else:
    print("POLICIA")

#OPERADOR OR
#Si se cumple una sola conducion se cumpla, toda la condicion seria True pero si ninguna se cumple seria False
if edad >= 18 or tiene_carnet:
    print("Puede conducir")
else:
    print("Policia")

#OPERADOR NOT
es_fin_de_semana = False
if not es_fin_de_semana:
    print("Hora de dormir")

#Anidad Condicionales
#
print("Anidar condicionales")
edad = 20
tiene_dinero = True
if edad >= 18:
    if tiene_dinero:
        print("Puede ir a la discoteca")
    else: 
        print("No puede ir")
else:
    print("No puede entra a la discoteca")

#Ejercicio mas facil
if edad < 18:
    print("No puede ir")
elif tiene_dinero:
    print("Si puede ir")
else:
    print("Quedate en casa") 


numero = 5
if numero :
    print("El nuemro no es cero")

numero = 0
if numero: 
    print("Aqui no entra nunca")

nombre = ""
if nombre: 
    print("El nombre no es vacio")

numero = 3 #asignacion
es_el_tres = numero == 3 #comparacion

if es_el_tres:
    print(f"El numero es el: {numero}")

#Operador ternaria: Forma concisa de un if-else en una linea de codigo
#[Codigo si cumple la condicion] if [condicional] else [codigo si no cumple]

edad = 17
mensaje ="Es mayor de edad" if edad >= 18 else "Es menor de edad"
print(mensaje)