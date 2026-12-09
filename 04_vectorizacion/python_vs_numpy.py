# Programación Paralela y Concurrente
# Práctica 4 – Paralelización automática y vectorización
# Damian Garibay

import numpy as np
import time
import statistics

# Tamaños solicitados
tamanos = [100_000, 1_000_000, 5_000_000]

# Cantidad de mediciones por método
repeticiones = 5


# -----------------------------------------
# SUMA TRADICIONAL (CICLO FOR)
# -----------------------------------------
def suma_tradicional(a, b):
    resultado = []

    for i in range(len(a)):
        resultado.append(a[i] + b[i])

    return resultado


# -----------------------------------------
# SUMA VECTORIZADA CON NumPy
# -----------------------------------------
def suma_vectorizada(a_np, b_np):
    return a_np + b_np


# -----------------------------------------
# MEDICIÓN DE TIEMPO
# -----------------------------------------
def medir_tiempo(funcion, a, b):
    tiempos = []

    for _ in range(repeticiones):
        inicio = time.perf_counter()

        resultado = funcion(a, b)

        fin = time.perf_counter()
        tiempos.append(fin - inicio)

    return statistics.median(tiempos), resultado


# -----------------------------------------
# PROGRAMA PRINCIPAL
# -----------------------------------------
print("COMPARACIÓN: PYTHON VS NUMPY")
print("-" * 65)

for n in tamanos:

    print(f"\nTamaño de listas: {n:,} elementos")

    # Crear listas tradicionales
    a = list(range(n))
    b = list(range(n))

    # Crear arreglos NumPy equivalentes
    a_np = np.arange(n, dtype=np.int64)
    b_np = np.arange(n, dtype=np.int64)

    # Preparar ambas funciones antes de medir
    suma_tradicional(a, b)
    suma_vectorizada(a_np, b_np)

    # Medir versión tradicional
    tiempo_for, resultado_for = medir_tiempo(
        suma_tradicional, a, b
    )

    # Medir versión vectorizada
    tiempo_numpy, resultado_numpy = medir_tiempo(
        suma_vectorizada, a_np, b_np
    )

    # Comprobar que los resultados coinciden
    iguales = np.array_equal(
        np.asarray(resultado_for, dtype=np.int64),
        resultado_numpy
    )

    # Calcular factor de aceleración
    aceleracion = tiempo_for / tiempo_numpy

    print(f"Tiempo Python for: {tiempo_for:.6f} s")
    print(f"Tiempo NumPy:      {tiempo_numpy:.6f} s")
    print(f"Aceleración:       {aceleracion:.2f} veces")
    print(f"Resultados iguales: {iguales}")

print("\nExperimento finalizado.")
