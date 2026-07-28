import asyncio
import time


async def tarea1() :

    print("Iniciando tarea 1....")
    await asyncio.sleep(2)
    return "Tarea 1 completada!!!"
    
async def tarea2():
    print("Iniciando tarea 2...")
    await asyncio.sleep(3)
    return "Tarea 2 completada!!!"

async def tarea3():
    print("Iniciando tarea 3")
    await asyncio.sleep(1)
    return "Tarea 3 completada!!!"

async def main():
    tiempo_inicial = time.time()
    L = await asyncio.gather(
        tarea1(),
        tarea2(),
        tarea3()

        )
    tiempo_actual = time.time()
    tiempo_total = tiempo_actual - tiempo_inicial
    print(tiempo_total)
    print(L)

asyncio.run(main())

    