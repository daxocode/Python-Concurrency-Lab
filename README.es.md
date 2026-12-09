# Laboratorio de concurrencia en Python

[English](README.md) · **Español**

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-vectorizaci%C3%B3n-013243?logo=numpy)
![Licencia MIT](https://img.shields.io/badge/licencia-MIT-blue)

Prácticas de la materia **Programación Paralela y Concurrente**, organizadas como un solo laboratorio. Cubren hilos,
sincronización (Productor–Consumidor, Lectores–Escritores), procesos, `asyncio`, el modelo de actores y vectorización con NumPy, y cada una compara
sus resultados contra una versión secuencial.

La pregunta que las une: **¿cuándo hace la concurrencia que un programa en Python sea realmente más rápido?**

![Gráfica de aceleración](docs/aceleracion.png)

## Contenido

| Carpeta | Tema | Qué muestra |
|---|---|---|
| [`01_hilos`](01_hilos) | Introducción a los hilos | Tres hilos que alternan sus impresiones; el mismo trabajo tarda 5 s de forma concurrente y 15 s de forma secuencial |
| [`02_suma_con_hilos`](02_suma_con_hilos) | Suma con N hilos | Divide del 1 al 1,000,000 en rangos, espera a los hilos y compara contra la suma secuencial |
| [`03_sincronizacion`](03_sincronizacion) | Productor–Consumidor y Lectores–Escritores | Un buffer limitado (`queue.Queue`, 5 espacios) entre un productor rápido y un consumidor lento; semáforos que permiten varios lectores a la vez pero dan acceso exclusivo a los escritores |
| [`04_vectorizacion`](04_vectorizacion) | Ciclo de Python vs. NumPy | Suma elemento a elemento con 100 mil, 1 millón y 5 millones de elementos (mediana de 5 mediciones) |
| [`05_asincronia`](05_asincronia) | Bloqueante vs. asíncrono | Cuatro descargas simuladas con `time.sleep` contra `asyncio.gather` |
| [`06_multiprocesamiento`](06_multiprocesamiento) | Grupo de procesos | Suma de 100,000 números aleatorios con `multiprocessing.Pool` (4 procesos) |
| [`07_modelo_actores`](07_modelo_actores) | Modelo de actores | Cliente, coordinador y trabajadores que solo se comunican por buzones (`asyncio.Queue`) |
| [`08_comparativa`](08_comparativa) | Hilos vs. procesos | La misma tarea de cálculo de forma secuencial, con hilos y con procesos |

## Resultados

Medidos en un equipo Linux de 2 núcleos con Python 3.11. Los tiempos cambian de una computadora a otra; lo importante
son las tendencias.

| Experimento | Secuencial | Concurrente / paralelo | Aceleración |
|---|---|---|---|
| 3 tareas que esperan 0.5 s diez veces (hilos) | 15.01 s | 5.00 s | 3.0x |
| 4 descargas simuladas (`asyncio`) | 5.33 s | 1.57 s | 3.4x |
| 6 pedidos atendidos por 3 actores trabajadores | 11.0 s de trabajo | 4.00 s | 2.75x |
| Suma del 1 al 20,000,000, cálculo puro (hilos) | 0.425 s | 0.428 s | 0.99x |
| Suma del 1 al 20,000,000, cálculo puro (procesos) | 0.425 s | 0.217 s | 1.96x |
| Suma de una lista de 100,000 números (4 procesos) | 0.0015 s | 0.0279 s | 0.06x |
| Suma de una lista de 10,000,000 números (4 procesos) | 0.135 s | 0.261 s | 0.52x |
| Suma elemento a elemento de 1,000,000 de elementos (NumPy) | 0.0456 s | 0.0014 s | 32x |

Todos los programas verifican que el resultado concurrente coincida con el secuencial.

## Conclusiones

1. **Los hilos ayudan cuando las tareas esperan, no cuando calculan.** Por el Global Interpreter Lock (GIL) de CPython,
   solo un hilo ejecuta código de Python a la vez. Los hilos hicieron 3 veces más rápidas las tareas con esperas, pero la
   suma de cálculo puro no mejoró nada.
2. **Los procesos evitan el GIL, pero tienen un costo.** Enviando solo los límites del rango, 2 procesos casi redujeron el
   tiempo a la mitad. Cuando cada proceso tuvo que recibir una parte de la lista (Práctica 6), copiar los datos costó más
   que la suma misma, y la versión paralela fue *más lenta* incluso con 10 millones de números. El paralelismo conviene
   cuando hay mucho cálculo por cada byte que se transfiere.
3. **`asyncio` es la opción más ligera para entrada/salida.** Un solo hilo y sin locks: el tiempo total es el de la descarga
   más larga, no la suma de todas.
4. **El paso de mensajes evita el estado compartido.** En el modelo de actores nadie toca los datos de otro actor, así que
   no se necesitan locks. Productor–Consumidor y Lectores–Escritores muestran el otro enfoque: datos compartidos protegidos con una cola segura para hilos y con semáforos.
   Esa versión da preferencia a los lectores, por lo que un escritor podría esperar indefinidamente si siguen llegando
   lectores.
5. **Antes de paralelizar, vectoriza.** NumPy ejecuta el ciclo en código compilado y fue unas 30 veces más rápido con un
   solo núcleo, más que cualquiera de las otras técnicas.

## Cómo ejecutarlo

```bash
pip install -r requirements.txt   # NumPy (Práctica 4) y Matplotlib (gráfica)

python 01_hilos/hilos_concurrentes.py
python 02_suma_con_hilos/suma_con_hilos.py 4             # número de hilos
python 03_sincronizacion/productor_consumidor.py
python 03_sincronizacion/lectores_escritores.py
python 04_vectorizacion/python_vs_numpy.py
python 05_asincronia/descargas_async.py
python 06_multiprocesamiento/suma_con_procesos.py         # opcional: cantidad de números
python 07_modelo_actores/actores_asyncio.py
python 08_comparativa/hilos_vs_procesos.py               # opcional: N y número de partes
```

Para actualizar la gráfica con tus propias mediciones, cambia los valores en
[`docs/generar_grafica.py`](docs/generar_grafica.py) y ejecútalo.

<details>
<summary>Ejemplo de salida: modelo de actores</summary>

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

## Autor

**Carlos Damian Garibay Vargas** · Estudiante de Ingeniería en Computación · [GitHub @daxocode](https://github.com/daxocode)

Licencia [MIT](LICENSE).
