# Programación Paralela y Concurrente
# Práctica 7 – Modelos de concurrencia
# Damian Garibay

import asyncio
import time

# CONFIGURACIÓN

PEDIDOS = [
    (1, 2.0),
    (2, 1.0),
    (3, 3.0),
    (4, 1.5),
    (5, 2.5),
    (6, 1.0)
]

NUM_TRABAJADORES = 3


# MENSAJES CON MARCA DE TIEMPO

def registrar(mensaje):
    tiempo = time.perf_counter() - inicio
    print(f"[{tiempo:5.2f}s] {mensaje}", flush=True)


# ACTOR TRABAJADOR

async def trabajador(identificador, buzon, coordinador):
    while True:
        mensaje = await buzon.get()

        if mensaje["tipo"] == "DETENER":
            registrar(f"Trabajador {identificador}: finalizando")
            break

        pedido = mensaje["pedido"]
        duracion = mensaje["duracion"]

        registrar(
            f"Trabajador {identificador} RECIBE pedido {pedido}"
        )

        # Simular procesamiento sin bloquear
        await asyncio.sleep(duracion)

        registrar(
            f"Trabajador {identificador} TERMINA pedido {pedido}"
        )

        # Enviar resultado al coordinador
        await coordinador.put({
            "tipo": "RESULTADO",
            "pedido": pedido,
            "trabajador": identificador
        })

        registrar(
            f"Trabajador {identificador} ENVIA resultado {pedido}"
        )


# ACTOR COORDINADOR

async def actor_coordinador(
    buzon,
    buzones_trabajadores,
    buzon_cliente,
    total_pedidos
):
    siguiente = 0
    completados = 0

    while completados < total_pedidos:

        mensaje = await buzon.get()

        if mensaje["tipo"] == "PEDIDO":

            # Distribución circular
            trabajador_id = siguiente % NUM_TRABAJADORES

            siguiente += 1

            registrar(
                f"Coordinador RECIBE pedido {mensaje['pedido']}"
            )

            await buzones_trabajadores[trabajador_id].put({
                "tipo": "PROCESAR",
                "pedido": mensaje["pedido"],
                "duracion": mensaje["duracion"]
            })

            registrar(
                f"Coordinador ASIGNA pedido {mensaje['pedido']} "
                f"a Trabajador {trabajador_id + 1}"
            )

        elif mensaje["tipo"] == "RESULTADO":

            completados += 1

            registrar(
                f"Coordinador RECIBE resultado "
                f"del pedido {mensaje['pedido']}"
            )

            await buzon_cliente.put({
                "tipo": "CONFIRMACION",
                "pedido": mensaje["pedido"]
            })

    # Indicar a los trabajadores que terminen
    for buzon_trabajador in buzones_trabajadores:
        await buzon_trabajador.put({"tipo": "DETENER"})

    registrar("Coordinador: todos los pedidos procesados")


# ACTOR CLIENTE

async def actor_cliente(buzon_coordinador, buzon_cliente):

    # Enviar pedidos
    for pedido, duracion in PEDIDOS:
        registrar(f"Cliente ENVIA pedido {pedido}")

        await buzon_coordinador.put({
            "tipo": "PEDIDO",
            "pedido": pedido,
            "duracion": duracion
        })

    # Esperar confirmaciones
    for _ in PEDIDOS:
        mensaje = await buzon_cliente.get()

        registrar(
            f"Cliente RECIBE confirmacion "
            f"del pedido {mensaje['pedido']}"
        )


# PROGRAMA PRINCIPAL

async def main():
    global inicio
    inicio = time.perf_counter()

    buzon_coordinador = asyncio.Queue()
    buzon_cliente = asyncio.Queue()

    buzones_trabajadores = [
        asyncio.Queue()
        for _ in range(NUM_TRABAJADORES)
    ]

    # Crear actores trabajadores
    tareas_trabajadores = [
        asyncio.create_task(
            trabajador(
                i + 1,
                buzones_trabajadores[i],
                buzon_coordinador
            )
        )
        for i in range(NUM_TRABAJADORES)
    ]

    # Crear actor coordinador
    tarea_coordinador = asyncio.create_task(
        actor_coordinador(
            buzon_coordinador,
            buzones_trabajadores,
            buzon_cliente,
            len(PEDIDOS)
        )
    )

    # Crear actor cliente
    tarea_cliente = asyncio.create_task(
        actor_cliente(
            buzon_coordinador,
            buzon_cliente
        )
    )

    # Esperar a que todos finalicen
    await asyncio.gather(
        tarea_cliente,
        tarea_coordinador,
        *tareas_trabajadores
    )

    registrar("SISTEMA FINALIZADO CORRECTAMENTE")


if __name__ == "__main__":
    asyncio.run(main())
