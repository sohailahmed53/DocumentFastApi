from sqlalchemy.orm import Session
from app.models.document import Document, DocumentStatus

def update_document_status(db: Session, document_id: str, status: DocumentStatus):
    document = db.query(Document).filter(Document.id == document_id).first()

    if not document:
        return None

    document.status = status
    db.commit()
    db.refresh(document)

    return document
