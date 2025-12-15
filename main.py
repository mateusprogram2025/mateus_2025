from fastapi import FastAPI

# Inicializa a aplicação FastAPI
app = FastAPI()

# Endpoint Raiz (Original)
@app.get("/")
def read_root():
    return {"message": "API está funcionando! Olá do Render com FastAPI"}

# Novo Endpoint: Saudar um nome
@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Olá, {name}! Bem-vindo ao FastAPI no Render."}