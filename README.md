# Python Concurrency Lab

**English** · [Español](README.es.md)

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-vectorization-013243?logo=numpy)
![License MIT](https://img.shields.io/badge/license-MIT-blue)

Practices from my **Parallel and Concurrent Programming** course, organized as one lab. They cover threads,
synchronization (Producer–Consumer, Readers–Writers), processes, `asyncio`, the actor model and NumPy vectorization, and each one measures
its own results against a sequential version.

The question that connects them: **when does concurrency actually make a Python program faster?**

![Speedup chart](docs/aceleracion.png)

## Contents

| Folder | Topic | What it shows |
|---|---|---|
| [`01_hilos`](01_hilos) | Introduction to threads | Three threads alternating their output; the same work takes 5 s concurrently vs. 15 s sequentially |
| [`02_suma_con_hilos`](02_suma_con_hilos) | Sum with N threads | Splits 1–1,000,000 into ranges, joins the threads and checks the result against the sequential sum |
| [`03_sincronizacion`](03_sincronizacion) | Producer–Consumer and Readers–Writers | A bounded buffer (`queue.Queue`, 5 slots) between a fast producer and a slow consumer; semaphores that allow many readers at once but give writers exclusive access |
| [`04_vectorizacion`](04_vectorizacion) | Python loop vs. NumPy | Element-wise sum for 100k, 1M and 5M elements (median of 5 runs) |
| [`05_asincronia`](05_asincronia) | Blocking vs. asynchronous | Four simulated downloads with `time.sleep` vs. `asyncio.gather` |
| [`06_multiprocesamiento`](06_multiprocesamiento) | Process pool | Sum of 100,000 random numbers with `multiprocessing.Pool` (4 processes) |
| [`07_modelo_actores`](07_modelo_actores) | Actor model | Client, coordinator and workers that only communicate through mailboxes (`asyncio.Queue`) |
| [`08_comparativa`](08_comparativa) | Threads vs. processes | The same CPU-bound task run sequentially, with threads and with processes |

## Results

Measured on a 2-core Linux machine with Python 3.11. Absolute times change from computer to computer; the trends are
what matter.

| Experiment | Sequential | Concurrent / parallel | Speedup |
|---|---|---|---|
| 3 tasks that wait 0.5 s ten times (threads) | 15.01 s | 5.00 s | 3.0x |
| 4 simulated downloads (`asyncio`) | 5.33 s | 1.57 s | 3.4x |
| 6 orders handled by 3 worker actors | 11.0 s of work | 4.00 s | 2.75x |
| Sum 1–20,000,000, CPU-bound (threads) | 0.425 s | 0.428 s | 0.99x |
| Sum 1–20,000,000, CPU-bound (processes) | 0.425 s | 0.217 s | 1.96x |
| Sum of a 100,000-number list (4 processes) | 0.0015 s | 0.0279 s | 0.06x |
| Sum of a 10,000,000-number list (4 processes) | 0.135 s | 0.261 s | 0.52x |
| Element-wise sum of 1,000,000 elements (NumPy) | 0.0456 s | 0.0014 s | 32x |

Every program checks that the concurrent result matches the sequential one.

## Conclusions

1. **Threads help when tasks wait, not when they compute.** Because of CPython's Global Interpreter Lock (GIL), only one
   thread runs Python code at a time. Threads made waiting tasks 3x faster, but the CPU-bound sum didn't improve at all.
2. **Processes bypass the GIL, but they have a cost.** With only range limits to send, 2 processes almost halved the time.
   When each process had to receive part of a list (Practice 6), copying the data cost more than the sum itself, and
   the parallel version was *slower* even with 10 million numbers. Parallelism pays off when there is a lot of computation
   per byte transferred.
3. **`asyncio` is the lightest option for I/O.** One thread and no locks: the total time is the longest download, not the
   sum of all of them.
4. **Message passing avoids shared state.** In the actor model nobody touches another actor's data, so no locks are
   needed. Producer–Consumer and Readers–Writers show the other approach: shared data protected by a thread-safe queue and by semaphores. That version favors readers,
   so writers could starve if readers kept arriving.
5. **Before parallelizing, vectorize.** NumPy runs the loop in compiled code and was about 30x faster on a single core,
   more than any of the other techniques here.

## Running

```bash
pip install -r requirements.txt   # NumPy (Practice 4) and Matplotlib (chart)

python 01_hilos/hilos_concurrentes.py
python 02_suma_con_hilos/suma_con_hilos.py 4             # number of threads
python 03_sincronizacion/productor_consumidor.py
python 03_sincronizacion/lectores_escritores.py
python 04_vectorizacion/python_vs_numpy.py
python 05_asincronia/descargas_async.py
python 06_multiprocesamiento/suma_con_procesos.py         # optional: amount of numbers
python 07_modelo_actores/actores_asyncio.py
python 08_comparativa/hilos_vs_procesos.py               # optional: N and number of parts
```

Code and comments are in Spanish, as written for the course. To update the chart with your own measurements, edit the
values in [`docs/generar_grafica.py`](docs/generar_grafica.py) and run it.

<details>
<summary>Sample output: actor model</summary>

```
[ 0.00s] Cliente ENVIA pedido 1
[ 0.00s] Coordinador RECIBE pedido 1
[ 0.00s] Coordinador ASIGNA pedido 1 a Trabajador 1
[ 0.00s] Trabajador 1 RECIBE pedido 1
[ 1.00s] Trabajador 2 TERMINA pedido 2
[ 1.00s] Trabajador 2 ENVIA resultado 2
[ 1.00s] Coordinador RECIBE resultado del pedido 2
[ 1.00s] Cliente RECIBE confirmacion del pedido 2
...
[ 4.00s] SISTEMA FINALIZADO CORRECTAMENTE
```
</details>

## Author

**Carlos Damian Garibay Vargas** · Computer Engineering student · [GitHub @daxocode](https://github.com/daxocode)

Licensed under the [MIT License](LICENSE).
