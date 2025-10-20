"""
File Upload API
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import uuid
import aiofiles

from app.core.document_parser import DocumentParser

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document for conversion

    Supported formats: PDF, DOCX, TXT, ePub
    """
    # Validate file type
    allowed_extensions = [".pdf", ".docx", ".txt", ".epub"]
    file_ext = Path(file.filename).suffix.lower()

    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
        )

    # Generate unique ID
    file_id = str(uuid.uuid4())
    file_path = UPLOAD_DIR / f"{file_id}{file_ext}"

    # Save file
    try:
        async with aiofiles.open(file_path, 'wb') as f:
            content = await file.read()
            await f.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")

    # Extract text
    try:
        parser = DocumentParser()
        text = parser.extract_text(str(file_path))
        text_length = len(text)
    except Exception as e:
        file_path.unlink()  # Clean up file
        raise HTTPException(status_code=500, detail=f"Failed to extract text: {str(e)}")

    return {
        "file_id": file_id,
        "filename": file.filename,
        "file_type": file_ext,
        "text_length": text_length,
        "text_preview": text[:500] if len(text) > 500 else text,
        "message": "File uploaded successfully"
    }
