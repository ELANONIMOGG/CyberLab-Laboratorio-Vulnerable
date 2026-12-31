"""
CyberLab - Plataforma de hacking ético
Motor principal de la aplicación FastAPI.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import labs

# Crear tablas al inicio
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CyberLab API",
    description="Plataforma para desplegar máquinas virtuales vulnerables y practicar pentesting",
    version="1.0.0"
)

# Middleware para CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    """Endpoint de verificación de salud del servidor."""
    return {"status": "ok", "message": "CyberLab is running!"}

# Registrar routers
app.include_router(labs.router, prefix="/api")
