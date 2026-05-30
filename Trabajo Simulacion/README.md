# Trabajo de simulacion: generadores pseudoaleatorios

Este trabajo muestra tres formas simples de generar numeros pseudoaleatorios en Python:

- `gcl.py`: generador congruencial lineal.
- `cuadrados_medios.py`: metodo de los cuadrados medios.
- `python_random.py`: generador incluido en Python.

El archivo `generadores_aleatorios.py` ejecuta los tres generadores y, con la misma semilla y la misma cantidad de corridas, hace todo junto:

- muestra los numeros generados,
- calcula el test de chi-cuadrado,
- calcula el serial test,
- genera las imagenes de tendencia.

Ademas genera imagenes para observar si aparece alguna tendencia o patron:

- `tendencia_gcl.pgm`
- `tendencia_cuadrados_medios.pgm`
- `tendencia_python.pgm`

## Generador congruencial lineal

Usa la formula:

```text
X(n+1) = (a X(n) + c) mod m
```

Luego se divide por `m` para obtener numeros entre 0 y 1.

## Metodo de cuadrados medios

Eleva la semilla al cuadrado, toma los digitos centrales y los usa como nuevo valor.

## Generador de Python

Python incluye el modulo `random`, que ya trae un generador pseudoaleatorio listo para usar.

## Ejecucion

```bash
python generadores_aleatorios.py
```

## Imagen de tendencia

La funcion `generar_imagen_tendencia` toma pares consecutivos de numeros:

```text
(numero 1, numero 2), (numero 2, numero 3), ...
```

Cada par se marca como un punto negro en una imagen. Si los puntos quedan repartidos de forma pareja, el generador se comporta mejor. Si aparecen lineas, franjas o dibujos repetidos, puede existir una tendencia o patron.

Las imagenes se guardan en formato `.pgm`, que puede abrirse con editores de imagen como GIMP, IrfanView o algunos visores compatibles.
