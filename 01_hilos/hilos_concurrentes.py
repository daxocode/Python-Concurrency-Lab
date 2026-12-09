# Programación Paralela y Concurrente
# Práctica 1 – Introducción al uso de hilos (ejecución concurrente)
# Damian Garibay

import threading
import time

lock = threading.Lock()

# Función ejecutada por cada hilo
def imprimir_numeros(nombre):
    for numero in range(1, 11):
        with lock:
            print(f"{nombre}: {numero}", flush=True)

        time.sleep(0.5)

    with lock:
        print(f"{nombre} ha terminado.", flush=True)


# Programa principal
print("=== EJECUCIÓN CONCURRENTE ===")

inicio = time.perf_counter()

# Crear los tres hilos
hilos = []

for i in range(1, 4):
    hilo = threading.Thread(
        target=imprimir_numeros,
        args=(f"Hilo {i}",)
    )

    hilos.append(hilo)
    hilo.start()

# Esperar a que terminen todos los hilos
for hilo in hilos:
    hilo.join()

fin = time.perf_counter()

print("\nTodos los hilos finalizaron.")
print(f"Tiempo total: {fin - inicio:.2f} segundos")
