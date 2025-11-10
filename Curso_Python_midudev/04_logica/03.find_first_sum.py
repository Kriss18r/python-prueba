"""
Dado un array de numeros y un numero goal, encuentra los dos primeross numeros del array que sumen el numero goal y devuelve sus 
indices. Si no existe tal combinacion, devuelve None.

nums=[4, 5, 6, 2]
goal = 8

find_first_sum(nums,goal) # [2, 3]
"""
# def fin_first_sum(nums, goal):
        #early return, una validacion rapida
        #if len(nums) == 0: return none
##Bucles anidados
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] + nums[j] == goal:
#                 return [i, j]
#     return None

def fin_first_sum(nums, goal):
    seen ={} #diccionario para guardar el numero y su indice

    for index, value in enumerate(nums): #enumerar los numeros con su indice y su valor
        missing = goal - value #numero objetivo menos el valor
        if missing in seen: return [seen[missing], index] #Ver si el numero que falta ya lo vimos y de ahi retornaruna lista del numero que ya vimos con su ndice
        
        seen[value] = index #Guardar el numero actual a los vistos, porque no hemos encontrado la combinacion
    return None

nums = [4, 5, 6, 2]
goal= 8
result = fin_first_sum(nums, goal)
print(result)