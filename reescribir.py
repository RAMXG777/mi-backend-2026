from fastapi import FastAPI, Depends


app = FastAPI()
boxeadores_db = []
async def paginacion(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.get("/boxeadores/")
async def listar_boxeadores(pagina : dict = Depends(paginacion)):
    skip = pagina["skip"]
    limit = pagina["limit"]
    return boxeadores_db[skip: skip + limit]