from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from ..database import Base
import uuid
from datetime import datetime, timedelta

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    instances = relationship("LabInstance", back_populates="user")

class Lab(Base):
    __tablename__ = "labs"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    difficulty = Column(String, nullable=False)  # Easy, Medium, Hard
    docker_image = Column(String, nullable=False)
    flag = Column(String, nullable=False)
    points = Column(Integer, default=100)
    created_at = Column(DateTime, default=datetime.utcnow)

class LabInstance(Base):
    __tablename__ = "lab_instances"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    lab_id = Column(UUID(as_uuid=True), ForeignKey("labs.id"))
    container_id = Column(String, nullable=True)
    status = Column(String, default="starting")  # starting, running, stopped
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, default=lambda: datetime.utcnow() + timedelta(hours=2))
    user = relationship("User", back_populates="instances")
    lab = relationship("Lab")

class UserProgress(Base):
    __tablename__ = "user_progress"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    lab_id = Column(UUID(as_uuid=True), ForeignKey("labs.id"))
    flag_captured = Column(Boolean, default=False)
    captured_at = Column(DateTime, nullable=True)
