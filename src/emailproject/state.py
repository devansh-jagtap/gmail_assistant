from typing import NotRequired, TypedDict

from emailproject.models import (
    EmailClassification,
    EmailReply,
    GmailMessage,
    WebResearch,
)


class EmailAgentState(TypedDict):
    email: GmailMessage
    classification: NotRequired[EmailClassification]
    research_summary: NotRequired[str]
    research_sources: NotRequired[list[str]]
    draft_response: NotRequired[str]


class ResearchState(TypedDict):
    query: str
    research: NotRequired[WebResearch]


class ResponderState(TypedDict):
    email: GmailMessage
    classification: NotRequired[EmailClassification]
    research: NotRequired[WebResearch]
    reply: NotRequired[EmailReply]
