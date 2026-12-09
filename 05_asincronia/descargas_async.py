# Programación Paralela y Concurrente
# Práctica 5 – Simultaneidad y Asincronía
# Damian Garibay

import asyncio
import random
import time

ARCHIVOS = [
    "documento.pdf",
    "imagen.png",
    "video.mp4",
    "musica.mp3"
    ]

# DESCARGA SECUENCIAL
def descarga_secuencial(archivos, duraciones):
    inicio = time.perf_counter()
    for archivo, duracion in zip(archivos, duraciones):
        print(f"Iniciando: {archivo}")
        time.sleep(duracion)
        print(f"Finalizado: {archivo}")

    return time.perf_counter() - inicio

# DESCARGA ASÍNCRONA INDIVIDUAL
async def descargar_async(archivo, duracion):
    print(f"Iniciando: {archivo}")
    await asyncio.sleep(duracion)
    print(f"Finalizado: {archivo}")

# DESCARGA DE TODOS LOS ELEMENTOS ASINCRÓNICAMENTE
async def descarga_asincrona(archivos, duraciones):
    inicio = time.perf_counter()

    tareas = [
        descargar_async(archivo, duracion)
        for archivo, duracion in zip(archivos, duraciones)
    ]

    await asyncio.gather(*tareas)

    return time.perf_counter() - inicio

# PROGRAMA PRINCIPAL
def main():
    duraciones = [
        random.uniform(1, 4)
        for _ in ARCHIVOS
    ]
    print("DURACIONES SIMULADAS")
    for archivo, duracion in zip(ARCHIVOS, duraciones):
        print(f"{archivo}: {duracion:.2f} s")

    print("\n=== EJECUCION SECUENCIAL ===")
    tiempo_sec = descarga_secuencial(
        ARCHIVOS, duraciones
    )

    print("\n=== EJECUCION ASINCRONA ===")
    tiempo_async = asyncio.run(
        descarga_asincrona(ARCHIVOS, duraciones)
    )

    # Comparar resultados
    diferencia = tiempo_sec - tiempo_async
    aceleracion = tiempo_sec / tiempo_async
    reduccion = (diferencia / tiempo_sec) * 100

    print("\n=== TABLA COMPARATIVA ===")
    print(f"{'Metodo':<18} {'Tiempo (s)':>12}")
    print("-" * 32)
    print(f"{'Secuencial':<18} {tiempo_sec:>12.2f}")
    print(f"{'Asincrono':<18} {tiempo_async:>12.2f}")

    print(f"\nTiempo ahorrado: {diferencia:.2f} s")
    print(f"Aceleracion: {aceleracion:.2f}x")
    print(f"Reduccion de tiempo: {reduccion:.2f}%")

if __name__ == "__main__":
    main()
