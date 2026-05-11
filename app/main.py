from fastapi import FastAPI

app = FastAPI(
    title="Log de Performance API",
    description="API para registro e consulta de logs de performance",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Log de Performance API"}
