text ="RRRrrrJJJjjRrrjRj"
def balance(text):
    text = text.upper()

#contar facilmente el numero de veces que aárecee una letra
    count_r = text.count("R")
    count_j = text.count("J")

    print(f"Count_r: {count_r} Count_j: {count_j}")
    return count_r == count_j

print(balance("RRjjjR"))