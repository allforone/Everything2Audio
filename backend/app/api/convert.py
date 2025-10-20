"""
TTS Conversion API
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional
from pathlib import Path

from app.core.document_parser import DocumentParser
from app.services.tts_service import TTSService, TTSEngine

router = APIRouter()

UPLOAD_DIR = Path("uploads")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

class ConvertRequest(BaseModel):
    file_id: str
    engine: str = "edge"  # edge, openai, azure
    voice: str = "zh-CN-XiaoxiaoNeural"
    rate: str = "+0%"
    volume: str = "+0%"
    max_concurrent: int = 10

@router.post("/")
async def convert_to_speech(request: ConvertRequest, background_tasks: BackgroundTasks):
    """
    Convert uploaded document to speech
    """
    # Find uploaded file
    file_path = None
    for ext in [".pdf", ".docx", ".txt", ".epub"]:
        potential_path = UPLOAD_DIR / f"{request.file_id}{ext}"
        if potential_path.exists():
            file_path = potential_path
            break

    if not file_path:
        raise HTTPException(status_code=404, detail="File not found")

    # Extract text
    try:
        parser = DocumentParser()
        text = parser.extract_text(str(file_path))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to extract text: {str(e)}")

    # Prepare output path
    output_file = OUTPUT_DIR / f"{request.file_id}.mp3"

    # Convert to speech (in background)
    tts_service = TTSService()

    # For now, run synchronously (will add Celery for async in Phase 2)
    try:
        await tts_service.convert(
            text=text,
            output_file=str(output_file),
            engine=TTSEngine(request.engine),
            voice=request.voice,
            rate=request.rate,
            volume=request.volume,
            max_concurrent=request.max_concurrent
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Conversion failed: {str(e)}")

    return {
        "file_id": request.file_id,
        "status": "completed",
        "output_file": f"/api/download/{request.file_id}",
        "message": "Conversion completed successfully"
    }

@router.get("/{file_id}/status")
async def get_conversion_status(file_id: str):
    """
    Get conversion status (placeholder for future async implementation)
    """
    output_file = OUTPUT_DIR / f"{file_id}.mp3"

    if output_file.exists():
        return {
            "file_id": file_id,
            "status": "completed",
            "progress": 100
        }
    else:
        return {
            "file_id": file_id,
            "status": "processing",
            "progress": 50
        }
