from fastapi import FastAPI

# Cria a instância principal do FastAPI. O Render usa essa variável 'app'.
app = FastAPI()

# Endpoint raiz
@app.get("/")
def read_root():
    return {"message": "API está funcionando! Olá do Render com FastAPI!"}

# Endpoint de status (ótimo para verificar se a API está de pé)
@app.get("/status")
def get_status():
    return {"status": "OK", "framework": "FastAPI", "environment": "Render"}

# Exemplo de endpoint que recebe um parâmetro (item_id)
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "data": f"Você solicitou o item de número {item_id}"}