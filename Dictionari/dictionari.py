#deficion de datos con claves y valores

product = {
    "name" : "book",
    "quantity" : 3,
    "price" : 4.99
}

person = {
    "firs_name" : "Marcela",
    "last_name" : "Perez"
}
#ver que tipo de dato es 
print(type(product))

#ver que metodos se pueden hacer
print(dir(person))

print(person.keys())
print(person.items())

products = [
    {"name":"book", "price" : 10.99},
    {"name":"laptop", "price" : 1000},
]

print(products)