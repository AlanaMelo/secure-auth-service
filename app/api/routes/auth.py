from fastapi import APIRouter
from app.services.token_service import create_access_token, create_refresh_token

router = APIRouter()

@router.post("/login")
def login():
    # validar usuário
    access = create_access_token({"sub": "user_id"})
    refresh = create_refresh_token({"sub": "user_id"})

    return {
        "access_token": access,
        "refresh_token": refresh
    }