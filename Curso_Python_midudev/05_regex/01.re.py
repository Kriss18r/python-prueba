##
# Expresiones regulares
# Se utilizan para buscar y manipular cadenas de texto con un patron especifico.
"""Las expresiones regulares son una secuencia de caracteres que forman un patron de busqueda.
Se utilizan para la busqueda de cadenas de texto, validacion de datos, etc."""
# Ejemplo: validacion de correo#
"""¿Por que aprender Regex? 
1.Busqueda avanzada: Encontrar patrones especificos en textos grandes de forma rapida y precisa.(Un editor de Markdown solo usando regex)
2.Validacion de datos: Asegurarse que los datos que ingresa un usuario son correctos.
3.Manipulacion del texto: Extraer, reemplazar y modificar partes de la cadena de texto facilmente."""

#1. Importar el modulo de expresiones regulares "re"
import re
#2. Crear un patron, que es una cadena de texto que describe lo que queremos encontrar
pattern = "Hola"
#3. El texto donde queremos buscar
text = "Hola mundo"

#4. Usar funcion de busqueda de re
result = re.search(pattern, text)

if result:
    print("Hemos encontrado el patron de texto")
else:
    print("No hemos encontrado el patron")

#Metodos de regex

#.group() devulve la cadena que coincide con el pattern
print(result.group())

#.start() devolver la posicion inicial del la coincidencia
print(result.start())

#.end() devolver la posicion final de la coincidencia
print(result.end())

#EJERCICIOS CON REGEX

#Ejercicio 1
#Encuentra la primera ocurrencia de la palabra IA en el texto
#e indicar en que posicion empieza y termina la concidencia
pattern = "IA"
text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero solo hace falta ver como lo puede arruinar con las Regex para ir con cuidado"
found_ia = re.search(pattern, text)
if found_ia:
    print(f"Hemos encontrado el patron en la posicion {found_ia.start()} y termina en la posicion {found_ia.end()}")
else:
    print("No hemos encontrado el patron")

#Encontrar todas las concidencia de un patron
#.findall() devuelve una lista con todas las concidencias

text = "Me gusta Python. Python es lo maximo. Aunque Python no es tan dificil, pero apenas estoy aprendiendo Python"
pattern = "Python" #si colocamos un punto va a tomar cualquier caracter

matches = re.findall(pattern, text)
print(len(matches))


#.finditer() devuelve un iterador que contiene todos los resultados de la busqueda
text = "Me gusta Python. Python es lo maximo. Aunque Python no es tan dificil, pero apenas estoy aprendiendo Python"
pattern = "Python" #si colocamos un punto va a tomar cualquier caracter

matches = re.finditer(pattern, text)

for match in matches:
    print(match.group(), match.start(), match.end() )


    #Regularexpressions 101


##modificadores
#Los modificadores son opciones que se pueden agregar a un patron para cambiar su comportamiento
# re.IGNORECASE: ignora las mayusculas y minusculas#

pattern = "IA"
text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero solo hace falta ver como la Ia lo puede arruinar con las Regex para ir con cuidado, pero la ia no es tan mala."
found = re.findall(pattern, text, re.IGNORECASE)
if found:
    print(f"Hemos encontrado el patron {found} en el texto")
    print(f"Se encontro {len(found)} veces.")
else:
    print("No hemos encontrado el patron")

#Reemplazar el texto
#.sub() reemplaza todas las concidencias de un patron de texto
#
text = "Hola, mundo. Hola de nuevo" 
pattern = "Hola"
replacement = "Adios"
new_text = re.sub(pattern, replacement, text)
print(new_text)
