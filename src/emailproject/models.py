from typing import Literal

from pydantic import BaseModel, Field


Label = Literal["important", "newsletter", "personal", "spam"]


class GmailMessage(BaseModel):
    sender: str
    subject: str
    body: str


class EmailClassification(BaseModel):
    label: Label
    reason: str = Field(description="One short sentence explaining the label")


class WebSearchResult(BaseModel):
    title: str
    url: str
    content: str
    score: float

class WebResearch(BaseModel):
    query: str
    results: list[WebSearchResult]


class EmailReplyBody(BaseModel):
    body: str


class EmailReply(BaseModel):
    to: str
    body: str
