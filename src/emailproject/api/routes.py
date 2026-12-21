from fastapi import APIRouter

from emailproject.models import GmailMessage

router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "Hello World"}


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Gmail AI Agent API is running",
    }


@router.post("/emails/preview")
def preview_email(email: GmailMessage):
    return {
        "message": "Email received successfully",
        "email": email,
    }
