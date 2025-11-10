x = 5
while x > 0:
    x -= 1
    print(x)

print("Operaciones con while")

x = ["a", "b", "c"]
while x:
    x.pop(0)
    print(x)
    
##Else y while
print("Bucle while con else")
x = 5
while x > 0:
    x -= 1
    print(x)
else:
    print("El bucle ha terminado")


print("Bucle while con else")
x = 5
while x > 0:
    x -= 1
    print(x)
    if x==0:
        break
else:
    print("El bucle ha terminado")


##Bucles anidados
print("Bucle while anidado")
i = 0
j = 0
while i < 3:
    while j < 3:
        print(i, j)
        j += 1
    i += 1
    j = 0  # Reiniciar j para el siguiente ciclo de i

## Dibujo de un árbol con asteriscos
print("Dibujo de un árbol con asteriscos")
z = 7
x = 1
while z > 0:
    print(' ' * z +'*' * x + ' ' * z)
    x += 2
    z -= 1

## Serie de Fibonacci
print("Serie de Fibonacci")
a = int(input("Ingrese un número: "))
b, c = 0, 1

while c < a:
    print(c)
    b, c = c, c + b

##Indexado de una lista
print("Indexado de una lista")

text = str(input("Ingrese una palabra: "))
i = 0
while i < len(text):
    print(text[:i + 1])
    i += 1

