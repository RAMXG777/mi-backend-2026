from fastapi import FastAPI, status, HTTPException, Depends, Header
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class Boxeador(BaseModel):
    nombre: str = Field(min_length = 2, max_length = 30)
    peso: float = Field(gt = 0, le = 150)
    altura: float = Field(gt = 0, le = 250)
    estilo: str = Field(min_length = 3, max_length = 20)

    @field_validator("nombre")
    def validar_nombre(cls, v: str) -> str:
        if any(c.isdigit() for c in v):
            raise ValueError("El nombre no puede contener números")
        return v

class PeleaCreate(BaseModel):
    boxeador1_id: int = Field(gt = 0)
    boxeador2_id: int = Field(gt = 0)
    resultado: str = Field(default="pendiente")

    @field_validator("resultado")
    def validar_resultado(cls, v: str) -> str:
        permitidos = ["boxeador1", "boxeador2", "empate", "pendiente"]
        if v not in permitidos:
            raise ValueError(f"Resultado no válido. Debe ser uno de: {permitidos}")
        return v




class PeleaResponse(BaseModel): 
    id: int
    boxeador1_id: int 
    boxeador2_id: int 
    resultado: str 

async def paginacion(skip: int = 0, limit: int = 10):
    return{"skip": skip, "limit": limit}

async def validar_token(x_token: str = Header(...)):
    if x_token != "32158145":
        raise HTTPException(status_code=403, detail="Token inválido")
    return x_token

boxeadores_db = []
peleas_db = []

@app.get("/")
async def root():
    return {"mensaje": "Bienvenido al mundo del boxeo"}

@app.get("/boxeadores/")
async def crear_boxeador():
    return boxeadores_db
@app.get("/boxeadores/")
async def obtener_boxeador( pagina : dict = Depends(paginacion)):
    skip = pagina["skip"]
    limit = pagina["limit"]
    return boxeadores_db[skip: skip + limit]
    
    

@app.get("/boxeadores/{id}/records")
async def obtener_records(id: int):
    return {"id": id, "Victorias": 10, "derrotas": 2, "empates": 0}

@app.get("/boxeadores/{id}/estilo")
async def obtener_estilo(id: int):
    estilos = ["Peek-a-boo", "Out-boxer", "Infighter"]
    return {"id": id, "estilo": estilos[id % len(estilos)]}

@app.post("/boxeadores/", status_code=201)
async def crear_boxeador(boxeador: Boxeador, token: str = Depends(validar_token)):
    


    nuevo_id = len(boxeadores_db) + 1
    nuevo_boxeador = boxeador.model_dump()
    nuevo_boxeador["id"] = nuevo_id
    boxeadores_db.append(nuevo_boxeador)
    return nuevo_boxeador



@app.put("/boxeadores/{id}")
async def actualizar_boxeador(id: int, boxeador_actualizado: Boxeador):
    for i, boxeador in enumerate(boxeadores_db):
        if boxeador["id"] == id:
            datos = boxeador_actualizado.model_dump()
            datos["id"] = id
            boxeadores_db[i] = datos
            return boxeadores_db[i]
    raise HTTPException(status_code=404, detail="Boxeador no encontrado")


@app.delete("/boxeadores/{id}")
async def eliminar_boxeador(id: int):
    for i, boxeador in enumerate(boxeadores_db):
        if boxeador["id"] == id:
            del boxeadores_db[i]
            return {"mensaje": f"Boxeador con ID{id} eliminado"}
    
    raise HTTPException(status_code=404, detail="Boxeador no encontrado")



@app.get("/boxeadores/")
async def listar_boxeadores():
    return boxeadores_db


@app.post("/peleas/", status_code=201)
async def crear_pelea(pelea: PeleaCreate):
    boxeador1_existe = False
    for boxeador in boxeadores_db:
        if boxeador["id"] == pelea.boxeador1_id:
            boxeador1_existe = True
            break
    if not boxeador1_existe:
            raise HTTPException(status_code=404,detail="Boxeador 1 no encontrado")

    boxeador2_existe = False

    for boxeador in boxeadores_db:
        if boxeador["id"] == pelea.boxeador2_id:
            boxeador2_existe = True
            break

    if not boxeador2_existe:
            raise HTTPException(status_code=404, detail="Boxeador 2 no encontrado")
        

    if pelea.boxeador1_id == pelea.boxeador2_id:
        raise HTTPException(status_code=400, detail=("Los dos boxeadores no pueden ser iguales"))
    
    nuevo_id = len(peleas_db) + 1

    nueva_pelea = {
        "id": nuevo_id,
        "boxeador1_id": pelea.boxeador1_id,
        "boxeador2_id": pelea.boxeador2_id,
        "resultado":pelea.resultado
    }
    peleas_db.append(nueva_pelea)

    return nueva_pelea


@app.get("/peleas/")
async def listar_peleas():
   return peleas_db

@app.get("/peleas/{id}")
async def listar_peleas_id(id: int):
    for pelea in peleas_db:
        if pelea["id"] == id:
            return pelea
    raise HTTPException(status_code=404, detail="pelea no encontrada")

@app.put("/peleas/{id}")
async def actualizar_pelea(id: int, pelea_actualizada: PeleaCreate):
    for i, pelea in enumerate(peleas_db):
        if pelea["id"] == id:
            datos = pelea_actualizada.model_dump()
            datos["id"] = id
            peleas_db[i] = datos
            return peleas_db[i]


    raise HTTPException(status_code=404, detail="pelea no encontrada")

@app.delete("/peleas/{id}", status_code=204)
async def eliminar_pelea(id: int):
    for i, pelea in enumerate(peleas_db):
        if pelea["id"] == id:
           
            del peleas_db[i]

            return 

    raise HTTPException(status_code=404, detail="pelea no encontrada")

    

