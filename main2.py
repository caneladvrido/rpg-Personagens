from fastapi import FastAPI
from rotas.personagens import rota_personagens

app = FastAPI()
app.include_router(rota_personagens)
