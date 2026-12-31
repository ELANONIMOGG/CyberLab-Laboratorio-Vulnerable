"""
Seed de laboratorios de ejemplo.
Ejecutar: python seed.py
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal
from app.models.models import Lab

db = SessionLocal()

labs = [
    Lab(
        title="Web Starter",
        description="Laboratorio básico de SQL Injection en una aplicación web con PHP y MySQL.",
        difficulty="Easy",
        docker_image="cyberlab/web-starter:latest",
        flag="FLAG{web_starter_sql_injection}",
        points=100,
    ),
    Lab(
        title="API Security",
        description="API REST con vulnerabilidades de Broken Access Control.",
        difficulty="Medium",
        docker_image="cyberlab/api-security:latest",
        flag="FLAG{api_broken_access_control}",
        points=200,
    ),
    Lab(
        title="Linux PrivEsc",
        description="Entorno Linux con configuraciones inseguras para escalada de privilegios.",
        difficulty="Hard",
        docker_image="cyberlab/linux-privesc:latest",
        flag="FLAG{linux_privilege_escalation}",
        points=300,
    ),
]

for lab in labs:
    db.add(lab)

db.commit()
db.close()
print("Seed completado: laboratorios insertados.")
