# Programación Paralela y Concurrente
# Práctica 3, parte 1 – Productor–Consumidor
# Damian Garibay
#
# El productor es más rápido (0.5 s) que el consumidor (1 s), así que el buffer se va llenando.
# Si llega a su límite de 5 elementos, buffer.put() bloquea al productor hasta que haya espacio,
# y buffer.get() bloquea al consumidor mientras el buffer está vacío.

import threading
import time
import queue

buffer = queue.Queue(maxsize=5)

def productor():
    for i in range(10):
        item = f"Producto-{i}"
        buffer.put(item)
        print(f"Productor produjo: {item}   (en buffer: {buffer.qsize()})", flush=True)
        time.sleep(0.5)

    print("Productor terminó.", flush=True)

def consumidor():
    for i in range(10):
        item = buffer.get()
        print(f"Consumidor consumió: {item}   (en buffer: {buffer.qsize()})", flush=True)
        time.sleep(1)

    print("Consumidor terminó.", flush=True)

t1 = threading.Thread(target=productor)
t2 = threading.Thread(target=consumidor)
t1.start()
t2.start()
t1.join()
t2.join()
