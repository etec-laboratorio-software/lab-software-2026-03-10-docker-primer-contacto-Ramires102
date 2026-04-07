from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from Base_de_datos import db
from controladores import rutas

app = FastAPI(title="API Gymnastic")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:8080",
        "http://127.0.0.1:8080",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://127.0.0.1:3000",
        "http://localhost",
        "http://127.0.0.1",
    ],  # URLs del frontend
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos los headers
)


db.db_manager.inicializar_base_datos()

# Incluir rutas del router
app.include_router(rutas.router)

# Montar carpeta de imágenes de perfil para servir archivos estáticos
base_dir = os.path.dirname(__file__)
imagenes_dir = os.path.join(base_dir, "imagen_perfil")
if os.path.exists(imagenes_dir):
    app.mount("/imagen_perfil", StaticFiles(directory=imagenes_dir), name="imagen_perfil")


@app.get("/")
def read_root():
    return {"message": "Hola mundo"}
