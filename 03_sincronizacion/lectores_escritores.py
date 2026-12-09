# Programación Paralela y Concurrente
# Práctica 3, parte 2 – Lectores–Escritores
# Damian Garibay
#
# Solución con preferencia para lectores: varios lectores pueden leer al mismo tiempo,
# pero un escritor necesita acceso exclusivo al recurso.

import threading
import time
import random

# Recurso compartido y variables globales
dato_compartido = 100
lectores_activos = 0

# Semáforos binarios
mutex = threading.Semaphore(1)
recurso = threading.Semaphore(1)

# Lock para evitar mensajes mezclados
consola = threading.Lock()

def mostrar(mensaje):
    with consola:
        print(mensaje, flush=True)

# Función de los lectores
def lector(id_lector):
    global lectores_activos

    mostrar(f"Lector {id_lector} solicita acceso.")

    # Proteger contador de lectores
    mutex.acquire()
    lectores_activos += 1

    # Primer lector bloquea a los escritores
    if lectores_activos == 1:
        recurso.acquire()

    mutex.release()

    # INICIO SECCIÓN DE LECTURA
    mostrar(f"Lector {id_lector} leyendo: {dato_compartido}")
    time.sleep(random.uniform(0.5, 1.5))
    mostrar(f"Lector {id_lector} terminó de leer.")
    # FIN SECCIÓN DE LECTURA

    mutex.acquire()
    lectores_activos -= 1

    # Último lector libera el recurso
    if lectores_activos == 0:
        recurso.release()

    mutex.release()

# Función de los escritores
def escritor(id_escritor):
    global dato_compartido

    mostrar(f"Escritor {id_escritor} solicita acceso.")

    # Espera hasta tener acceso exclusivo
    recurso.acquire()

    # INICIO SECCIÓN CRÍTICA
    valor_anterior = dato_compartido
    mostrar(f"Escritor {id_escritor} modificando dato...")

    time.sleep(random.uniform(0.5, 1.5))

    dato_compartido = valor_anterior + 10

    mostrar(
        f"Escritor {id_escritor}: "
        f"{valor_anterior} -> {dato_compartido}"
    )
    # FIN SECCIÓN CRÍTICA

    # Liberar el recurso
    recurso.release()

# Programa principal
hilos = []

# Crear 4 lectores
for i in range(1, 5):
    hilos.append(
        threading.Thread(target=lector, args=(i,))
    )

# Crear 3 escritores
for i in range(1, 4):
    hilos.append(
        threading.Thread(target=escritor, args=(i,))
    )

# Iniciar los hilos
for hilo in hilos:
    hilo.start()

# Esperar a todos
for hilo in hilos:
    hilo.join()

mostrar(f"\nValor final del recurso: {dato_compartido}")
mostrar("Todos los procesos finalizaron.")
