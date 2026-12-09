# Programación Paralela y Concurrente
# Práctica 2 – Uso de hilos (threads) en Python
# Damian Garibay
#
# Uso: python suma_con_hilos.py [número de hilos]

import sys
import threading
import time

# Configuración

INICIO = 1
FIN = 1_000_000

if len(sys.argv) > 1:
    N = int(sys.argv[1])
else:
    N = int(input("Ingrese el número de hilos: "))

if N <= 0:
    print("El número de hilos debe ser mayor que 0.")
    sys.exit(1)

# Preparar estructuras

hilos = []

# Una posición para el resultado de cada hilo

resultados = [0] * N
cantidad_numeros = FIN - INICIO + 1

# Tamaño aproximado del rango de cada hilo

tamano_bloque = cantidad_numeros // N

# Función principal

def sumar_rango(inicio, fin, indice):
    suma = 0

    for numero in range(inicio, fin + 1):
        suma += numero

    resultados[indice] = suma

    print(
        f"Hilo {indice + 1}: "
        f"rango {inicio} - {fin} "
        f"→ suma = {suma}"
    )

# Crear y ejecutar los hilos

inicio_hilos = time.perf_counter()

for i in range(N):

    inicio_hilo = INICIO + i * tamano_bloque

    fin_hilo = inicio_hilo + tamano_bloque - 1

    # El último hilo recibe cualquier número restante de la división.
    if i == N - 1:
        fin_hilo = FIN

    hilo = threading.Thread(
        target=sumar_rango,
        args=(inicio_hilo, fin_hilo, i)
    )

    hilos.append(hilo)

    hilo.start()

# Esperar a que todos los hilos terminen

for hilo in hilos:
    hilo.join()

# Acumular los resultados parciales

suma_hilos = sum(resultados)

tiempo_hilos = time.perf_counter() - inicio_hilos

# Realizar suma secuencial

# Se usa una función, igual que en los hilos, para que la comparación sea justa:
# en Python un ciclo con variables locales es más rápido que uno con variables globales.
def sumar_secuencial(inicio, fin):
    suma = 0

    for numero in range(inicio, fin + 1):
        suma += numero

    return suma

inicio_secuencial = time.perf_counter()

suma_secuencial = sumar_secuencial(INICIO, FIN)

tiempo_secuencial = time.perf_counter() - inicio_secuencial

# Mostrar resultados

print("\nRESULTADOS")
print("-------------------------------")

print("Resultado utilizando hilos:", suma_hilos)
print("Resultado secuencial:      ", suma_secuencial)
print("Resultado esperado n(n+1)/2:", FIN * (FIN + 1) // 2)

print(f"\nTiempo con {N} hilo(s): {tiempo_hilos:.4f} s")
print(f"Tiempo secuencial:     {tiempo_secuencial:.4f} s")

# Comparación

if suma_hilos == suma_secuencial:
    print("\nLos resultados coinciden correctamente.")
else:
    print("\nERROR: Los resultados no coinciden.")
