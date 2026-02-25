from sqlalchemy.orm import Session
from app.models.document import Document
from app.utils.file_handler import save_file
from fastapi import UploadFile
from app.models.user import User
from fastapi import HTTPException


def upload_document(db: Session, file: UploadFile, current_user: User):

    file_path = save_file(file)

    new_document = Document(
        filename=file.filename,
        file_path=file_path,
        uploaded_by=current_user.id
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return new_document


def get_user_documents(db: Session, current_user: User):
    return db.query(Document).filter(
        Document.uploaded_by == current_user.id
    ).all()


def get_all_documents(db: Session):
    return db.query(Document).all()



def update_document_status(db: Session, document_id: str, status: str):

    document = db.query(Document).filter(Document.id == document_id).first()

    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    document.status = status

    db.commit()
    db.refresh(document)

    return document