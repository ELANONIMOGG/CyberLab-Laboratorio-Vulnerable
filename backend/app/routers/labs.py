from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4
from ..models.models import Lab, LabInstance, UserProgress
from ..schemas import LabResponse, StartLabRequest, SubmitFlagRequest
from ..database import get_db
from ..services.docker_manager import DockerManager

router = APIRouter(prefix="/labs", tags=["labs"])
docker = DockerManager()

@router.get("/", response_model=list[LabResponse])
def list_labs(db: Session = Depends(get_db)):
    return db.query(Lab).all()

@router.post("/start")
def start_lab(request: StartLabRequest, db: Session = Depends(get_db)):
    lab = db.query(Lab).filter(Lab.id == request.lab_id).first()
    if not lab:
        raise HTTPException(status_code=404, detail="Laboratorio no encontrado")
    # Simulación de usuario (en producción vendría del token JWT)
    user_id = uuid4()
    result = docker.start_lab(lab.docker_image, str(request.lab_id), str(user_id))
    instance = LabInstance(
        id=uuid4(),
        user_id=user_id,
        lab_id=request.lab_id,
        container_id=result["container_id"],
        status="running",
    )
    db.add(instance)
    db.commit()
    return {"instance_id": instance.id, "status": instance.status}

@router.post("/stop/{instance_id}")
def stop_lab(instance_id: str, db: Session = Depends(get_db)):
    instance = db.query(LabInstance).filter(LabInstance.id == instance_id).first()
    if not instance:
        raise HTTPException(status_code=404, detail="Instancia no encontrada")
    ok = docker.stop_lab(instance.container_id or "")
    instance.status = "stopped"
    db.commit()
    return {"ok": ok}

@router.post("/flag")
def submit_flag(request: SubmitFlagRequest, db: Session = Depends(get_db)):
    lab = db.query(Lab).filter(Lab.id == request.lab_id).first()
    if not lab:
        raise HTTPException(status_code=404, detail="Laboratorio no encontrado")
    if request.flag.strip() == lab.flag.strip():
        progress = UserProgress(
            user_id=uuid4(),
            lab_id=request.lab_id,
            flag_captured=True,
        )
        db.add(progress)
        db.commit()
        return {"success": True, "points": lab.points}
    return {"success": False}
