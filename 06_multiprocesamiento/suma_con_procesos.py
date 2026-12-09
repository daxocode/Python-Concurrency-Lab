# Programación Paralela y Concurrente
# Práctica 6 – Tareas Paralelas
# Damian Garibay


import multiprocessing
import random
import sys
import time


# SUMA DE SEGMENTOS
def sumar_segmento(segmento):
    suma = 0

    for numero in segmento:
        suma += numero

    return suma


# PROGRAMA PRINCIPAL
def main():

    # Uso: python suma_con_procesos.py [cantidad de números]  (por defecto 100,000)
    CANTIDAD = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000
    NUM_PROCESOS = 4

    # Generar los mismos datos para ambas pruebas
    numeros = [
        random.randint(1, 100)
        for _ in range(CANTIDAD)
    ]

    print("=== COMPARACION DE RENDIMIENTO ===")
    print(f"Cantidad de numeros: {CANTIDAD:,}")
    print(f"Procesos utilizados: {NUM_PROCESOS}")

    # EJECUCIÓN SECUENCIAL
    print("\n--- EJECUCION SECUENCIAL ---")

    inicio_sec = time.perf_counter()

    suma_secuencial = sumar_segmento(numeros)

    fin_sec = time.perf_counter()

    tiempo_sec = fin_sec - inicio_sec

    print(f"Resultado: {suma_secuencial}")
    print(f"Tiempo: {tiempo_sec:.6f} segundos")

    # DIVISIÓN DE TAREAS
    tamano = CANTIDAD // NUM_PROCESOS

    # El último segmento recibe los números sobrantes si la división no es exacta
    segmentos = [
        numeros[i * tamano:(i + 1) * tamano if i < NUM_PROCESOS - 1 else CANTIDAD]
        for i in range(NUM_PROCESOS)
    ]

    # EJECUCIÓN PARALELA
    print("\n--- EJECUCION PARALELA ---")

    inicio_par = time.perf_counter()

    with multiprocessing.Pool(
        processes=NUM_PROCESOS
    ) as pool:

        resultados = pool.map(
            sumar_segmento,
            segmentos
        )

    # Acumular resultados parciales
    suma_paralela = sum(resultados)

    fin_par = time.perf_counter()

    tiempo_par = fin_par - inicio_par

    for i, resultado in enumerate(resultados):
        print(f"Proceso {i + 1}: suma = {resultado}")

    print(f"Resultado total: {suma_paralela}")
    print(f"Tiempo: {tiempo_par:.6f} segundos")

    # COMPARACIÓN
    print("\n=== TABLA COMPARATIVA ===")

    print(f"{'Metodo':<18} {'Tiempo (s)':>14}")
    print("-" * 34)
    print(f"{'Secuencial':<18} {tiempo_sec:>14.6f}")
    print(f"{'Paralelo':<18} {tiempo_par:>14.6f}")

    # ACELERACIÓN
    aceleracion = tiempo_sec / tiempo_par

    print(f"\nAceleracion: {aceleracion:.2f}x")

    # VERIFICAR RESULTADOS
    if suma_secuencial == suma_paralela:
        print("Los resultados coinciden.")
    else:
        print("ERROR: Los resultados son diferentes.")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
