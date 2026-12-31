import docker
from typing import Optional

class DockerManager:
    def __init__(self):
        self.client = docker.from_env()

    def start_lab(self, image: str, lab_id: str, user_id: str) -> dict:
        """Despliega un contenedor vulnerable de forma aislada."""
        container = self.client.containers.run(
            image,
            detach=True,
            mem_limit="512m",
            nano_cpus=500000000,  # 0.5 CPU
            network_mode="bridge",
            labels={"lab_id": lab_id, "user_id": user_id},
            remove=True,
        )
        return {"container_id": container.id, "status": "running"}

    def stop_lab(self, container_id: str) -> bool:
        """Detiene y elimina un contenedor."""
        try:
            container = self.client.containers.get(container_id)
            container.stop()
            container.remove()
            return True
        except Exception:
            return False

    def get_status(self, container_id: str) -> Optional[str]:
        try:
            container = self.client.containers.get(container_id)
            return container.status
        except Exception:
            return None
