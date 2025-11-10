#modulos de nosotros
#modulos de internet
#bibliotecas de python

#Tenemos 3 opciones

#Los modulos nos permite usar codigo ya creado para no estar en la tarea repetitiva de crearlo tantas veces desde 0
#Cuando creamos una aplicacion real normalmente se unas las 3 opciones 


#Modulos de python
#Ejemplo

# from datetime import timedelta, date

# print(timedelta(minutes=100))

#Modulos de nosotros ya creados
# from fmath import add, resta

# resta(1,2)
# add(20,45)

#Modulos desde internet y como usar
#entrar a pip y copiar el codigo en la terminal

from colorama import Fore, Back, Style,init
init(convert=True)
print(Fore.RED + 'Hola mundo')
