# Programación Paralela y Concurrente
# Práctica 1, parte 2 – La misma tarea sin hilos (ejecución secuencial)
# Damian Garibay

import time

# Función para imprimir los números
def imprimir_numeros(nombre):
    for numero in range(1, 11):
        print(f"{nombre}: {numero}", flush=True)

        time.sleep(0.5)

    print(f"{nombre} ha terminado.", flush=True)


# Programa principal
print("=== EJECUCIÓN SECUENCIAL ===")

inicio = time.perf_counter()

# Ejecutar las tareas una por una
imprimir_numeros("Tarea 1")
imprimir_numeros("Tarea 2")
imprimir_numeros("Tarea 3")

fin = time.perf_counter()

print("\nTodas las tareas finalizaron.")
print(f"Tiempo total: {fin - inicio:.2f} segundos")
