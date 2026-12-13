
from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "admin123":
        return {
            "message": "Login successful",
            "username": username
        }

    return {"message": "Invalid username or password"}
