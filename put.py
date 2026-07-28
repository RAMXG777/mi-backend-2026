from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class FichaMiembro(BaseModel):
    nombre: str
    rango: str
nueva_ficha = {1: {"nombre": }}