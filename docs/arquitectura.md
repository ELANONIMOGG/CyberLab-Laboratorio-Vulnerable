# Propuesta de Arquitectura Técnica: CyberLab

## 1. Visión General
CyberLab es una plataforma de laboratorios de ciberseguridad basada en contenedores aislados. El sistema permite a los usuarios desplegar entornos vulnerables bajo demanda, interactuar con ellos y validar el aprendizaje mediante la captura de *flags*.

## 2. Diagrama de Arquitectura
```mermaid
graph TD
    User[Usuario (React)] <-->|HTTPS/WebSockets| API[FastAPI Backend]
    API <-->|SQL| DB[(PostgreSQL)]
    API <-->|Docker Socket/Proxy| Docker[Docker Engine]
    Docker --> Lab1[Contenedor Vulnerable A]
    Docker --> Lab2[Contenedor Vulnerable B]
```

## 3. Componentes Principales

### Backend (FastAPI)
*   Actúa como orquestador y API de gestión.
*   Gestiona la autenticación, despliegue de contenedores y validación de *flags*.
*   Utiliza la librería oficial `docker-py` para interactuar con Docker Engine.

### Frontend (React)
*   Interfaz de usuario para la selección de laboratorios, panel de control de instancias y consola de interacción (terminal web).
*   Se comunica con el backend mediante REST API y WebSockets.

### Docker (Aislamiento)
*   **Aislamiento de Red**: Cada instancia de laboratorio se lanza en una red Docker privada (`bridge` network) exclusiva para ese contenedor y el proxy de acceso del usuario, evitando la comunicación entre laboratorios de diferentes usuarios.
*   **Límites de Recursos**: Se aplican restricciones estrictas (`mem_limit`, `nano_cpus`) en cada contenedor para prevenir ataques de denegación de servicio (DoS) hacia la infraestructura anfitriona.
*   **Seguridad**: El acceso al socket de Docker debe estar protegido por un proxy intermedio (ej. *socat* o un contenedor sidecar especializado) para restringir las capacidades del API a solo los comandos necesarios.

## 4. Estructura de la Base de Datos (PostgreSQL)

*   **Users**: `id`, `username`, `email`, `password_hash`, `created_at`.
*   **Labs**: `id`, `title`, `description`, `difficulty`, `technology_tags`, `docker_image`, `entry_script`.
*   **Flags**: `id`, `lab_id`, `flag_content`, `points`.
*   **LabInstances**: `id`, `user_id`, `lab_id`, `container_id`, `status` (running/stopped), `created_at`, `expires_at`.
*   **UserProgress**: `user_id`, `lab_id`, `flag_captured` (boolean), `captured_at`.

## 5. Comunicación y WebSockets

Se utilizará WebSockets para proporcionar feedback en tiempo real del ciclo de vida del contenedor al frontend:
*   **Eventos**:
    *   `lab_starting`: El contenedor se está creando.
    *   `lab_ready`: El contenedor está activo y accesible.
    *   `lab_error`: Error durante el despliegue.
    *   `lab_timeout`: La instancia ha excedido el tiempo de vida permitido (TTL) y se cerrará.

## 6. Modelo de Datos para Máquinas Vulnerables

Para definir una máquina vulnerable, utilizaremos un modelo flexible:

```json
{
  "lab_id": "uuid",
  "metadata": {
    "title": "SQL Injection Basic",
    "difficulty": "Easy",
    "technology": ["PHP", "MySQL", "Apache"],
    "description": "Exploit a SQL vulnerability to gain admin access."
  },
  "docker_config": {
    "image": "cyberlab/sqli-lab:latest",
    "exposed_ports": { "80/tcp": 8080 },
    "env_vars": { "DB_USER": "admin", "DB_PASS": "secret" }
  },
  "flags": [
    { "id": "f1", "type": "static", "value": "FLAG{sql_is_easy}" }
  ]
}
```

---

### Consideraciones Adicionales
1.  **TTL (Time To Live)**: Implementar una tarea de fondo (Celery/RQ) que destruya automáticamente las instancias después de X horas de inactividad o tiempo máximo de sesión.
2.  **Proxy de acceso**: Utilizar un proxy reverso como *Traefik* o *Nginx* integrado para enrutar el tráfico del usuario hacia el puerto interno del contenedor de forma dinámica.
