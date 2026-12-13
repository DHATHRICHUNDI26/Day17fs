
from fastapi import APIRouter

router = APIRouter(prefix="/ai", tags=["AI"])


@router.get("/status")
def ai_status():
    return {
        "message": "AI service is available",
        "status": "ready"
    }
