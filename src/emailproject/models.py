from pydantic import BaseModel


class GmailMessage(BaseModel):
    sender: str
    subject: str
    body: str
