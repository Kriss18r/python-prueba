##Para ver si un numero es par siempre usamos el modulo %, nos da el resto de la division: eggs % 2==2
def count_carnivore_dinosaur_egg(egg_list) -> int:
    """Esta funcion resive un lista de numeros enteros que representan la cantidad de huevos que han puesto
    diferentes dinosaurios en el parque jurasico y los numeros par son de carnivoros.
    Devuelve un numero con la suma de todos los huevos de carnivoros
    """

    total_carnivore_eggs = 0

    for eggs in egg_list:
        if eggs % 2 == 0:
            total_carnivore_eggs += eggs

    return total_carnivore_eggs
egg_list = [2,4,1,54,1,4,1,3,6]
print(count_carnivore_dinosaur_egg(egg_list))