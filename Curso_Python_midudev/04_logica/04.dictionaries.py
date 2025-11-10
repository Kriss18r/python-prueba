#Diccionarios
#Los diccoinarios son colecciones de clave-valor.
# Sirven para almacenar datos relacionados#

#Ejemplo tipico de diccionario

persona = {
    "nombre" : "Kristin",
    "edad" : 18,
    "estudiante" : True,
    "calificacion" : [3, 5, 4],
    "sociales" :{
        "ig" : "krisrestrepoo",
        "facebook" : "Kristin Restrepo"
    }
}

#Para acceder a los valores
print(persona["nombre"])
print(persona["calificacion"][2])
print(persona["sociales"]["ig"])

#Cambiar valores al acceder
persona["nombre"] = "Vanessa"
persona["estudiante"] = False

print(persona)

#Eliminar completamente una propiedad

del persona["edad"]
print(persona)

#Otra forma de eliminar pero tambien recuperarlo se usa el pop
estudiante = persona.pop("estudiante")
print(f" Estudiante: {estudiante}")

print(persona)

#Sobreescribir un diccionario con otro diccionario
a = {"name": "Kristin", "age": 18}
b = {"name": "Kristin", "estudiante": False}

a.update(b)
print(a)

#comprobar si existe una propiedad
print("name" in persona)
print("nombre" in persona)

#Para obtener todas las claves
print("Keys: ")
print(persona.keys())

#Para obtener todos los valores
print("Values: ")
print(persona.values())

#Para obtener claves como valor
print("Items: ")
print(persona.items())