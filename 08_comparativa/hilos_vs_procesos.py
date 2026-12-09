# Programación Paralela y Concurrente
# Comparativa final – Hilos vs. procesos en una tarea de cálculo (CPU)
# Damian Garibay
#
# Suma los números del 1 al N dividiendo el rango en partes, igual que la Práctica 1,
# pero ahora con tres estrategias: secuencial, hilos y procesos.
# A diferencia de la Práctica 6, a cada proceso solo se le envían los límites de su rango
# (dos números) y no una lista, así que casi no hay costo de comunicación.
#
# Uso: python hilos_vs_procesos.py [N] [partes]   (por defecto N = 20,000,000 y partes = núcleos del equipo)

import os
import statistics
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def sumar_rango(limites):
    inicio, fin = limites
    suma = 0

    for numero in range(inicio, fin + 1):
        suma += numero

    return suma


def dividir(n, partes):
    tamano = n // partes
    rangos = []

    for i in range(partes):
        inicio = 1 + i * tamano
        fin = n if i == partes - 1 else inicio + tamano - 1
        rangos.append((inicio, fin))

    return rangos


def secuencial(rangos):
    return sumar_rango((rangos[0][0], rangos[-1][1]))


def con_hilos(rangos):
    with ThreadPoolExecutor(max_workers=len(rangos)) as ejecutor:
        return sum(ejecutor.map(sumar_rango, rangos))


def con_procesos(rangos):
    with ProcessPoolExecutor(max_workers=len(rangos)) as ejecutor:
        return sum(ejecutor.map(sumar_rango, rangos))


def medir(funcion, rangos, repeticiones=3):
    tiempos = []

    for _ in range(repeticiones):
        inicio = time.perf_counter()
        resultado = funcion(rangos)
        tiempos.append(time.perf_counter() - inicio)

    return statistics.median(tiempos), resultado


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20_000_000
    partes = int(sys.argv[2]) if len(sys.argv) > 2 else (os.cpu_count() or 4)

    rangos = dividir(n, partes)
    esperado = n * (n + 1) // 2

    print("=== HILOS VS PROCESOS (TAREA DE CPU) ===")
    print(f"Suma del 1 al {n:,} en {partes} partes · núcleos disponibles: {os.cpu_count()}")

    t_sec, r_sec = medir(secuencial, rangos)
    t_hil, r_hil = medir(con_hilos, rangos)
    t_pro, r_pro = medir(con_procesos, rangos)

    print(f"\n{'Método':<12} {'Tiempo (s)':>11} {'Aceleración':>12}")
    print("-" * 37)
    for nombre, tiempo in (("Secuencial", t_sec), ("Hilos", t_hil), ("Procesos", t_pro)):
        print(f"{nombre:<12} {tiempo:>11.3f} {t_sec / tiempo:>11.2f}x")

    if r_sec == r_hil == r_pro == esperado:
        print("\nLos tres resultados coinciden con n(n+1)/2.")
    else:
        print("\nERROR: los resultados no coinciden.")


if __name__ == "__main__":
    main()
