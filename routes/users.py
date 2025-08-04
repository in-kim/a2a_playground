from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.user_service import UserService

router = APIRouter()

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_users()

@router.post("/users")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.create_user(name, email)