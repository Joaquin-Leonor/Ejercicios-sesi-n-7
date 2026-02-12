def contar_divisores_de_lista(num):

    contador = 0

    for i in range(1, num + 1):
        if num % i == 0:
            contador += 1

    return contador


lista_de_numeros = input("Ingrese numeros a verficar divisores separados por coma:")

lista = []
for num in lista_de_numeros.split(","):
    lista.append(int(num))


resultado = list(filter(lambda x: contar_divisores_de_lista(x) > 5, lista))


print("los números que tienen más de 5 divisores", resultado)
