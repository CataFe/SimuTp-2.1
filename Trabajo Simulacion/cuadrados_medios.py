def generar_cuadrados_medios(semilla, cantidad):
    digitos = 4
    x = semilla
    numeros = []

    for _ in range(cantidad):
        cuadrado = str(x * x).zfill(digitos * 2)
        inicio = digitos // 2
        medio = cuadrado[inicio:inicio + digitos]
        x = int(medio)
        numeros.append(x / 10**digitos)

    return numeros
