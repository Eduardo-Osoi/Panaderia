from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import models, schemas, auth
from ..database import get_db

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/login", response_model=schemas.Token)
def login(payload: schemas.LoginRequest, db: Session = Depends(get_db)):
    staff = db.query(models.StaffUser).filter(models.StaffUser.email == payload.email).first()
    if not staff or not auth.verify_password(payload.password, staff.password_hash):
        raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos")
    if not staff.active:
        raise HTTPException(status_code=403, detail="Esta cuenta está desactivada")

    staff.last_login = datetime.utcnow()
    db.commit()
    db.refresh(staff)

    token = auth.create_access_token({"sub": str(staff.id), "role": staff.role})
    return {"access_token": token, "token_type": "bearer", "staff": staff}


@router.get("/me", response_model=schemas.StaffOut)
def me(current: models.StaffUser = Depends(auth.get_current_staff)):
    return current
