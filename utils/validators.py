from fastapi import HTTPException

def validate_docx_file(file_content: bytes, filename: str) -> None:
    """Validate that uploaded file is a valid .docx file."""

    # Check file extension
    if not filename.lower().endswith('.docx'):
        raise HTTPException(
            status_code=400,
            detail="File must have .docx extension"
        )

    # Check file size (max 50MB)
    max_size = 50 * 1024 * 1024  # 50MB
    if len(file_content) > max_size:
        raise HTTPException(
            status_code=400,
            detail="File size must be less than 50MB"
        )

    # Check minimum file size (avoid empty files)
    if len(file_content) < 1000:  # 1KB minimum
        raise HTTPException(
            status_code=400,
            detail="File appears to be too small or empty"
        )

    # Check for .docx file signature (ZIP header)
    # .docx files are ZIP archives starting with 'PK'
    if len(file_content) >= 2:
        if file_content[:2] != b'PK':
            raise HTTPException(
                status_code=400,
                detail="File is not a valid .docx document (invalid file format)"
            )

    # Optional: Try to detect MIME type if python-magic is available
    try:
        import magic
        file_type = magic.from_buffer(file_content, mime=True)
        if file_type not in [
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'application/zip'  # .docx files are zip archives
        ]:
            raise HTTPException(
                status_code=400,
                detail="File is not a valid .docx document"
            )
    except ImportError:
        # python-magic not available, skip MIME type check
        pass
    except Exception:
        # If MIME detection fails, continue (the docx library will validate)
        pass