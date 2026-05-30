import math
from collections import Counter

from gcl import generar_gcl
from cuadrados_medios import generar_cuadrados_medios
from python_random import generar_python_random


def mostrar(nombre, numeros):
    print(f"\n{nombre}")
    vista = numeros[:10]
    print("Primeros 10 numeros:", vista)
    print("Cantidad generada:", len(numeros))


def test_chi_cuadrado(numeros, intervalos=10):
    frecuencias = [0] * intervalos
    esperado = len(numeros) / intervalos

    for numero in numeros:
        indice = int(numero * intervalos)
        if indice == intervalos:
            indice = intervalos - 1
        frecuencias[indice] += 1

    chi_cuadrado = 0
    for frecuencia in frecuencias:
        chi_cuadrado += ((frecuencia - esperado) ** 2) / esperado

    return chi_cuadrado


def serial_test(numeros):
    x = numeros[:-1]
    y = numeros[1:]
    cantidad_pares = len(x)

    if cantidad_pares == 0:
        return 0

    promedio_x = sum(x) / cantidad_pares
    promedio_y = sum(y) / cantidad_pares

    numerador = 0
    suma_x = 0
    suma_y = 0

    for i in range(cantidad_pares):
        dx = x[i] - promedio_x
        dy = y[i] - promedio_y
        numerador += dx * dy
        suma_x += dx**2
        suma_y += dy**2

    if suma_x == 0 or suma_y == 0:
        return 0

    return numerador / math.sqrt(suma_x * suma_y)


def run_test(numeros):
    signos = []

    for numero in numeros:
        signos.append(numero >= 0.5)

    n1 = sum(signos)
    n2 = len(signos) - n1

    if n1 == 0 or n2 == 0:
        return 0

    corridas = 1
    for i in range(1, len(signos)):
        if signos[i] != signos[i - 1]:
            corridas += 1

    media = 1 + (2 * n1 * n2) / (n1 + n2)
    varianza = (2 * n1 * n2 * (2 * n1 * n2 - n1 - n2)) / (
        ((n1 + n2) ** 2) * (n1 + n2 - 1)
    )

    if varianza == 0:
        return 0

    return (corridas - media) / math.sqrt(varianza)


def clasificar_poker(numero):
    digitos = f"{numero:.5f}".split(".")[1]
    repeticiones = sorted(Counter(digitos).values(), reverse=True)

    if repeticiones == [1, 1, 1, 1, 1]:
        return "todos_distintos"
    if repeticiones == [2, 1, 1, 1]:
        return "un_par"
    if repeticiones == [2, 2, 1]:
        return "dos_pares"
    if repeticiones == [3, 1, 1]:
        return "tercia"
    if repeticiones == [3, 2]:
        return "full"
    if repeticiones == [4, 1]:
        return "poker"
    return "quintilla"


def poker_test(numeros):
    probabilidades = {
        "todos_distintos": 0.3024,
        "un_par": 0.5040,
        "dos_pares": 0.1080,
        "tercia": 0.0720,
        "full": 0.0090,
        "poker": 0.0045,
        "quintilla": 0.0001,
    }

    observadas = Counter()
    for numero in numeros:
        categoria = clasificar_poker(numero)
        observadas[categoria] += 1

    chi_poker = 0
    for categoria, probabilidad in probabilidades.items():
        esperada = len(numeros) * probabilidad
        if esperada > 0:
            chi_poker += ((observadas[categoria] - esperada) ** 2) / esperada

    return chi_poker


def mostrar_resultados(nombre, numeros):
    mostrar(nombre, numeros)
    print("Chi-cuadrado:", test_chi_cuadrado(numeros))
    print("Serial test:", serial_test(numeros))
    print("Run test:", run_test(numeros))
    print("Poker test:", poker_test(numeros))


def generar_imagen_tendencia(nombre_archivo, numeros, ancho=300, alto=300):
    imagen = [[255 for _ in range(ancho)] for _ in range(alto)]

    for i in range(len(numeros) - 1):
        x = int(numeros[i] * (ancho - 1))
        y = int(numeros[i + 1] * (alto - 1))
        imagen[y][x] = 0

    with open(nombre_archivo, "w") as archivo:
        archivo.write("P2\n")
        archivo.write(f"{ancho} {alto}\n")
        archivo.write("255\n")

        for fila in imagen:
            archivo.write(" ".join(str(pixel) for pixel in fila) + "\n")


def main():
    cantidad = 10000
    semilla = 1234

    numeros_gcl = generar_gcl(semilla, cantidad)
    numeros_cuadrados = generar_cuadrados_medios(semilla, cantidad)
    numeros_python = generar_python_random(semilla, cantidad)

    mostrar_resultados("Generador Congruencial Lineal", numeros_gcl)
    mostrar_resultados("Metodo de los Cuadrados Medios", numeros_cuadrados)
    mostrar_resultados("Generador random de Python", numeros_python)

    generar_imagen_tendencia("tendencia_gcl.pgm", numeros_gcl)
    generar_imagen_tendencia(
        "tendencia_cuadrados_medios.pgm",
        numeros_cuadrados,
    )
    generar_imagen_tendencia("tendencia_python.pgm", numeros_python)


if __name__ == "__main__":
    main()
