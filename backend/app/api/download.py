"""
File Download API
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path

router = APIRouter()

OUTPUT_DIR = Path("outputs")

@router.get("/{file_id}")
async def download_audio(file_id: str):
    """
    Download converted audio file
    """
    output_file = OUTPUT_DIR / f"{file_id}.mp3"

    if not output_file.exists():
        raise HTTPException(status_code=404, detail="Audio file not found")

    return FileResponse(
        path=output_file,
        media_type="audio/mpeg",
        filename=f"{file_id}.mp3"
    )
