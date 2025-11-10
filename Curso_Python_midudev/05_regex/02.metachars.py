#
# META CARACTERES
# Los metacaracteres son simbolos especiales con signifacdos especificos en las expresiones regulares#

import re

#
# 1. El punto(.)
# Concidir con cualquier caracter expeto una nueva linea#

text = "Hola mundo, H0la de nuevo, H$la otra vez"
pattern = "H.la" #Hola, H0la, H$la

found = re.findall(pattern, text)

if (found):
    print(found)
else:
    print("No se ha encontrado el patrón")


text = "casa, cassa, cosa, cisa, cesa, causa"
pattern = "c.sa"

matches = re.findall(pattern, text)
print(matches)


#---------------------

text = "Hola mundo, H0la de nuevo, H$la otra vez"
pattern = r"H.la" #determinar que es una expresion regular

found = re.findall(pattern, text)

if (found):
    print(found)
else:
    print("No se ha encontrado el patrón")


#Como usar la barra invertida para anular el significado especial de un simbolo
text = "Mi casa es blanca.Y el coche es negro."
pattern = r"\."

matches = re.findall(pattern, text)
print(matches)


#Como buscar un digito del 0-9 con el simbolo: \d
text = "El numero de telefono es 123456789"
found = re.findall(r"\d{9}", text)

print(found)

## EJercicio: Detectar si hay un numero de españa en el texto gracias al prefijo +57
text = "Mi numero de celular es +57 3125419717 vale?"
pattern = r"\+57 \d{9}"

found = re.search(pattern, text)

if found: 
    print(f"Encontre el numero: {found.group()}")

##\w: Coincide con cualquier caracter alfanumerico (a-z) (A-Z) (0-9) _

text = "Kristin_8182"
pattern = r"\w"
found = re.findall(pattern, text)

print(found)

#\s: Coincide con cualquier espacio en blanco (espacio, tabulacion, salto de linea)

text ="Hola mundo\nAdios mundo"
pattern = r"\s"
matches = re.findall(pattern, text)
print(matches)

## ^: Concide con el principio de una cadena 
text = "423_name"
pattern = r"^\w" #Validar nombre de usuario
valid = re.search(pattern, text)

if valid:
    print("El nombre de usuario es valido")
else:
    print("El numero de usuario no es valido")


phone = "+57 3125419717"
pattern = r"^\+\d{1,3} "
valid =re.search(pattern, phone)

if valid:
    print("El numero de telefono es valido")
else:
    print("El numero de telefono no es valido")


## $: Coincide con el final de una cadena

text = "Hola mundo"
