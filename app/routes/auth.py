from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.auth_service import register_user
from app.schemas.user import UserLogin,TokenResponse
from app.services.auth_service import login_user
from app.dependencies.auth_dependency import get_current_user
from app.dependencies.role_checker import admin_only


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, user)


@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):
    return login_user(db, user)



@router.get("/me")
def get_me(current_user = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "role": current_user.role
    }

@router.get("/admin-test")
def admin_test(current_user = Depends(admin_only)):
    return {"message": "Welcome Admin"}