
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4

app = FastAPI(title="Document Upload API")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {".pdf", ".txt"}

ALLOWED_CONTENT_TYPES = {
    ".pdf": "application/pdf",
    ".txt": "text/plain"
}


@app.get("/")
def home():
    return {"message": "Document Upload API"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    original_name = Path(file.filename or "").name
    extension = Path(original_name).suffix.lower()

    # Check extension
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed"
        )

    # Check content type
    if file.content_type != ALLOWED_CONTENT_TYPES[extension]:
        raise HTTPException(
            status_code=400,
            detail="Invalid content type"
        )

    # Read maximum allowed size plus one byte
    content = await file.read(MAX_FILE_SIZE + 1)

    # Check file size
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 5 MB"
        )

    # Validate actual file content
    if extension == ".pdf":
        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file content"
            )

    if extension == ".txt":
        try:
            decoded = content.decode("utf-8")
            if "\x00" in decoded:
                raise ValueError("Binary content detected")
        except (UnicodeDecodeError, ValueError):
            raise HTTPException(
                status_code=400,
                detail="Invalid TXT file content"
            )

    # Generate unique filename
    unique_name = f"document_{uuid4().hex}{extension}"

    file_path = UPLOAD_DIR / unique_name

    # Save file
    file_path.write_bytes(content)

    return {
        "message": "File uploaded successfully",
        "filename": unique_name,
        "size": len(content),
        "status": "completed"
    }


# List uploaded files
@app.get("/files")
def list_files():

    files = []

    for file_path in UPLOAD_DIR.iterdir():
        if file_path.is_file():
            files.append({
                "filename": file_path.name,
                "size": file_path.stat().st_size
            })

    return {
        "total_files": len(files),
        "files": files
    }
