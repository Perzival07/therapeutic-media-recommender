from fastapi import APIRouter
from datetime import datetime

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Therapeutic Media Recommender API"
    }


@router.get("/status")
async def status():
    """
    Detailed status endpoint
    """
    return {
        "api": "operational",
        "nlp_models": "loading...",  # Will update later
        "llm_connection": "pending",  # Will update later
        "database": "not_configured"
    }
