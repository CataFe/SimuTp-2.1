import random


def generar_python_random(semilla, cantidad):
    random.seed(semilla)
    numeros = []

    for _ in range(cantidad):
        numeros.append(random.random())

    return numeros
