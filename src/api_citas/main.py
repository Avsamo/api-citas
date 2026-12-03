from fastapi import FastAPI

app = FastAPI()


@app.get("/salud")
def salud():
    return {"message": "¡Hola! La API de citas está funcionando correctamente."}
