def ordenar_panqueques(lista):

    pasos = []

    for tamaño in range(len(lista), 1, -1):

        mayor = max(lista[:tamaño])
        posicion = lista.index(mayor)

        if posicion != tamaño - 1:

            if posicion != 0:
                lista[:posicion+1] = lista[:posicion+1][::-1]
                pasos.append(posicion + 1)

            lista[:tamaño] = lista[:tamaño][::-1]
            pasos.append(tamaño)

    return pasos
