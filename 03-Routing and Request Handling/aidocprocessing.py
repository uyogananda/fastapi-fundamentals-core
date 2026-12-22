
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    Header,
    HTTPException,
    Query,
    BackgroundTasks
)

from pydantic import BaseModel
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone

app = FastAPI(title="AI Document Processing API")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024

documents = {}


# Response model
class DocumentResponse(BaseModel):
    document_id: str
    filename: str
    title: str
    document_type: str
    status: str
    client_version: str | None
    created_at: datetime


# Background processing function
def process_document(document_id: str):

    if document_id not in documents:
        return

    # Start processing
    documents[document_id]["status"] = "processing"

    # Placeholder for actual AI processing
    documents[document_id]["status"] = "completed"


# 1. UPLOAD DOCUMENT
@app.post(
    "/documents/upload",
    response_model=DocumentResponse,
    status_code=201
)
async def upload_document(
    file: UploadFile = File(...),
    title: str = Form(...),
    document_type: str = Form(...),
    client_version: str | None = Header(default=None, alias="X-Client-Version")
):

    # Validate extension
    extension = Path(file.filename or "").suffix.lower()

    if extension not in {".pdf", ".txt"}:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed"
        )

    # Validate MIME type
    allowed_types = {
        ".pdf": "application/pdf",
        ".txt": "text/plain"
    }

    if file.content_type != allowed_types[extension]:
        raise HTTPException(
            status_code=400,
            detail="Invalid content type"
        )

    # Read and check file size
    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 5 MB"
        )

    # Validate actual content
    if extension == ".pdf":
        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF content"
            )

    else:
        try:
            decoded = content.decode("utf-8")
            if "\x00" in decoded:
                raise ValueError("Binary content")
        except (UnicodeDecodeError, ValueError):
            raise HTTPException(
                status_code=400,
                detail="Invalid TXT content"
            )

    # Generate unique ID and filename
    document_id = str(uuid4())
    unique_filename = f"{document_id}{extension}"

    # Save file
    file_path = UPLOAD_DIR / unique_filename
    file_path.write_bytes(content)

    # Store document information
    document = {
        "document_id": document_id,
        "filename": unique_filename,
        "title": title,
        "document_type": document_type,
        "status": "uploaded",
        "client_version": client_version,
        "created_at": datetime.now(timezone.utc)
    }

    documents[document_id] = document

    return document


# 2. GET ONE DOCUMENT
@app.get(
    "/documents/{document_id}",
    response_model=DocumentResponse
)
def get_document(document_id: str):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return documents[document_id]


# 3. GET ALL DOCUMENTS WITH FILTERING
@app.get(
    "/documents",
    response_model=list[DocumentResponse]
)
def get_documents(
    status: str | None = None,
    document_type: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)
):

    result = list(documents.values())

    if status:
        result = [
            doc for doc in result
            if doc["status"].lower() == status.lower()
        ]

    if document_type:
        result = [
            doc for doc in result
            if doc["document_type"].lower() == document_type.lower()
        ]

    return result[skip:skip + limit]


# 4. PROCESS DOCUMENT
@app.post(
    "/documents/{document_id}/process",
    response_model=DocumentResponse,
    status_code=202
)
def start_processing(
    document_id: str,
    background_tasks: BackgroundTasks
):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if documents[document_id]["status"] in {
        "queued", "processing", "completed"
    }:
        raise HTTPException(
            status_code=409,
            detail="Document is already processing or completed"
        )

    # Mark as queued
    documents[document_id]["status"] = "queued"

    # Add background processing task
    background_tasks.add_task(
        process_document,
        document_id
    )

    return documents[document_id]


# 5. HOME
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Document Processing API",
        "total_documents": len(documents)
    }
