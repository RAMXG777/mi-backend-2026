import httpx
import time
import asyncio

async def obtener_pokemon(nombre: str):
   try:
      async with httpx.AsyncClient() as client:
         url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"
         respuesta = await client.get(url)
         respuesta.raise_for_status()
         datos = respuesta.json()
         return {"nombre": datos["name"], "peso": datos["weight"], "habilidades": datos["abilities"], "altura": datos["height"]}
   except httpx.HTTPStatusError:
      return {"nombre": nombre, "error": "No encontrado"}
   except Exception as e:
    return {"Nombre": nombre, "error": str(e)}

async def main():
   nombres = ["pikachu", "charizard", "bulbasaur", "squirtle", "pidgey", "rattata"]
   inicio = time.time()

   tareas = [obtener_pokemon(n) for n in nombres]
   resultados = await asyncio.gather(*tareas)
   final = time.time()

   for resultado in resultados:
      print(resultado)
   print(f"Tiempo total: {final - inicio:.2f} segundos")

if __name__ == "__main__":
   asyncio.run(main())


    