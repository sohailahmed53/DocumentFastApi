from fastapi import FastAPI
from app.core.database import engine, Base
from app.models import user  # important import
from app.routes import auth
from app.models import user, document
from app.routes import document


app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Document Management API Running 🚀"}

app.include_router(auth.router)

app.include_router(document.router)