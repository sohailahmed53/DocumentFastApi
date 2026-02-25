from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth_dependency import get_current_user
from app.schemas.document import DocumentResponse
from app.services.document_service import upload_document,get_user_documents ,get_all_documents

from app.crud.document import update_document_status
from app.dependencies.auth_dependency import get_current_user
from app.models.document import DocumentStatus
from fastapi import HTTPException



router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload", response_model=DocumentResponse)
def upload(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return upload_document(db, file, current_user)



from app.dependencies.role_checker import admin_only


# 👤 USER - View own documents
@router.get("/my-documents", response_model=list[DocumentResponse])
def my_documents(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return get_user_documents(db, current_user)


#  ADMIN - View all documents
@router.get("/all", response_model=list[DocumentResponse])
def all_documents(
    db: Session = Depends(get_db),
    current_user = Depends(admin_only)
):
    return get_all_documents(db)



@router.put("/approve/{document_id}", response_model=DocumentResponse)
def approve_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user : dict= Depends(get_current_user)
):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    return update_document_status(db, document_id, DocumentStatus.approved)

@router.put("/reject/{document_id}")
def reject_document(
    document_id: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    return update_document_status(db, document_id, DocumentStatus.rejected)
