from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    
    db_user = models.User(
        name=user.name,
        email=user.email,
        role=user.role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    db_user = db.query(models.User).filter(models.User.id == user_id).first()

    db.delete(db_user)
    db.commit()

    return {"message": "User deleted"}