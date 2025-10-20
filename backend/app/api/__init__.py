"""
API Router
"""

from fastapi import APIRouter

from app.api import upload, convert, download

router = APIRouter()

# Include sub-routers
router.include_router(upload.router, prefix="/upload", tags=["upload"])
router.include_router(convert.router, prefix="/convert", tags=["convert"])
router.include_router(download.router, prefix="/download", tags=["download"])
