from fastapi import FastAPI, Header, HTTPException

app = FastAPI()
async def validar_token(x_token: str = Header(...)):
    if x_token != "32158145":
        raise HTTPException(status_code=403, detail="Token inválido")
    return x_token