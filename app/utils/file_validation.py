import os
from fastapi import HTTPException, status, UploadFile
from typing import Tuple, Optional
from ..config import get_settings

settings = get_settings()

def validate_file(
    file: UploadFile, 
    allowed_content_types: Optional[list] = None,
    max_size_mb: Optional[int] = None
) -> None:
    """
    Validate the uploaded file for type and size.
    
    Args:
        file: The uploaded file object from FastAPI
        allowed_content_types: List of allowed MIME types (default: ['application/pdf'])
        max_size_mb: Maximum file size in MB (default: from settings)
        
    Raises:
        HTTPException: If file validation fails
    """
    if allowed_content_types is None:
        allowed_content_types = settings.allowed_file_types
    
    if max_size_mb is None:
        max_size_bytes = settings.max_upload_size
    else:
        max_size_bytes = max_size_mb * 1024 * 1024
    
    # Check if file is empty
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file uploaded"
        )
    
    # Get file extension
    file_extension = os.path.splitext(file.filename)[1].lower()
    
    # Simple validation for PDF files
    if file_extension != '.pdf':
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"File type '{file_extension}' is not allowed. Only PDF files are supported."
        )
    
    # Check file size
    file_size = get_file_size(file)
    if file_size > max_size_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum allowed size of {max_size_bytes/1024/1024:.1f}MB"
        )

def get_file_size(file: UploadFile) -> int:
    """Get the size of an uploaded file in bytes"""
    # Save current position
    current_position = file.file.tell()
    
    # Move to end of file
    file.file.seek(0, 2)  # 0 bytes from end
    size = file.file.tell()
    
    # Reset file pointer
    file.file.seek(current_position)
    
    return size
