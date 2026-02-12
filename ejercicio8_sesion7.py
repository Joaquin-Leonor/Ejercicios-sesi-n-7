def contar_las_vocales(palabra):

    contador = 0

    for letra in palabra:
        if letra in "AEIOU":
            contador += 1

    return contador


palabras = input("Ingrese una lista de palabras separadas por una coma: ") .upper()

lista = []

for palabra in palabras.split(","):
    lista.append(palabra)


resultado = list(map(contar_las_vocales, lista))


print("Cantidad de vocales por palabra:", resultado)
