def hanoi(n, inicio, hasta, final):

    if n == 0:
        return 0

    m1 = hanoi(n - 1, inicio, final, hasta)
    m2 = 1
    m3 = hanoi(n - 1, inicio, hasta, final)

    return m1 + m2 + m3
n = int(input("Ingrese cantidad de discos: " .upper()))

if 0 <= n <= 20:
    total = hanoi(n, "A", "C", "B")
    print("Movimientos mínimos:" .upper(), total)
else:
    print("Fuera de rango" .upper())
