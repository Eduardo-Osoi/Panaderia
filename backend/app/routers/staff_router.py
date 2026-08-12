from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api/staff", tags=["staff"])


@router.get("", response_model=List[schemas.StaffOut])
def list_staff(
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    return db.query(models.StaffUser).order_by(models.StaffUser.name).all()


@router.post("", response_model=schemas.StaffOut)
def create_staff(
    payload: schemas.StaffCreate,
    db: Session = Depends(get_db),
    _admin: models.StaffUser = Depends(auth.require_admin),
):
    existing = db.query(models.StaffUser).filter(models.StaffUser.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un empleado con ese correo")
    data = payload.model_dump()
    password = data.pop("password")
    staff = models.StaffUser(**data, password_hash=auth.hash_password(password))
    db.add(staff)
    db.commit()
    db.refresh(staff)
    return staff


@router.put("/{staff_id}", response_model=schemas.StaffOut)
def update_staff(
    staff_id: int,
    payload: schemas.StaffUpdate,
    db: Session = Depends(get_db),
    _admin: models.StaffUser = Depends(auth.require_admin),
):
    staff = db.query(models.StaffUser).filter(models.StaffUser.id == staff_id).first()
    if not staff:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    data = payload.model_dump(exclude_unset=True)
    if "password" in data:
        password = data.pop("password")
        if password:
            staff.password_hash = auth.hash_password(password)
    for field, value in data.items():
        setattr(staff, field, value)
    db.commit()
    db.refresh(staff)
    return staff


@router.delete("/{staff_id}")
def delete_staff(
    staff_id: int,
    db: Session = Depends(get_db),
    _admin: models.StaffUser = Depends(auth.require_admin),
):
    staff = db.query(models.StaffUser).filter(models.StaffUser.id == staff_id).first()
    if not staff:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    db.delete(staff)
    db.commit()
    return {"ok": True}
