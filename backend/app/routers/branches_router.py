from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api/branches", tags=["branches"])


@router.get("", response_model=List[schemas.BranchOut])
def list_branches(
    db: Session = Depends(get_db),
    _staff: models.StaffUser = Depends(auth.get_current_staff),
):
    return db.query(models.Branch).order_by(models.Branch.name).all()


@router.post("", response_model=schemas.BranchOut)
def create_branch(
    payload: schemas.BranchCreate,
    db: Session = Depends(get_db),
    _admin: models.StaffUser = Depends(auth.require_admin),
):
    branch = models.Branch(**payload.model_dump())
    db.add(branch)
    db.commit()
    db.refresh(branch)
    return branch


@router.delete("/{branch_id}")
def delete_branch(
    branch_id: int,
    db: Session = Depends(get_db),
    _admin: models.StaffUser = Depends(auth.require_admin),
):
    branch = db.query(models.Branch).filter(models.Branch.id == branch_id).first()
    if not branch:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada")
    db.delete(branch)
    db.commit()
    return {"ok": True}
