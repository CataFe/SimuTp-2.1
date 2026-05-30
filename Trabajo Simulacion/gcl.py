def generar_gcl(semilla, cantidad):
    a = 1664525
    c = 1013904223
    m = 2**32

    x = semilla
    numeros = []

    for _ in range(cantidad):
        x = (a * x + c) % m
        numeros.append(x / m)

    return numeros
