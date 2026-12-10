from fastapi import FastAPI
from app.database import Base, engine
from app.routers import libros

# Crea automáticamente el archivo libros.db y la tabla "libros"
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Biblioteca - Gestión de Libros",
    description="API REST con FastAPI y SQLite para gestionar un catálogo de libros.",
    version="1.0.0"
)

app.include_router(libros.router)

@app.get("/", tags=["Inicio"])
def raiz():
    return {"mensaje": "API de Libros activa", "docs": "/docs"}