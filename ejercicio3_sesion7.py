def contar_parametros_caracteres(frase):
    diccionario = {}
    for caracter in frase:

        if caracter in diccionario:
            diccionario[caracter] += 1
        else:
            diccionario[caracter] = 1
    return diccionario
frase = input("Ingrese frase: ")
diccionario = contar_parametros_caracteres(frase)
print(diccionario)
