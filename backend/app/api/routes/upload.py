from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import UploadResponse
from app.core.config import get_settings
import os
import uuid

router = APIRouter()
settings = get_settings()


@router.post("/upload", response_model=UploadResponse)
async def upload_browsing_history(file: UploadFile = File(...)):
    """
    Upload browsing history file (Google Takeout format)
    """
    # Create upload directory if not exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # Validate file size
    contents = await file.read()
    if len(contents) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Max size: {settings.MAX_UPLOAD_SIZE} bytes"
        )
    
    # Generate unique file ID
    file_id = str(uuid.uuid4())
    file_path = os.path.join(settings.UPLOAD_DIR, f"{file_id}_{file.filename}")
    
    # Save file
    with open(file_path, "wb") as f:
        f.write(contents)
    
    return UploadResponse(
        success=True,
        message="File uploaded successfully",
        file_id=file_id,
        entries_count=None  # Will parse later
    )
