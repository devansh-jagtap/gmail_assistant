import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel, Field

from emailproject.models import GmailMessage

Label = Literal["important", "newsletter", "personal", "spam"]


class EmailClassification(BaseModel):
    label: Label
    reason: str = Field(description="One short sentence explaining the label")


class ClassifierState(TypedDict):
    sender: str
    subject: str
    body: str
    label: Label
    reason: str


def classify_node(state: ClassifierState) -> dict[str, str]:
    classifier = ChatOpenAI(model="gpt-4o-mini", temperature=0).with_structured_output(
        EmailClassification
    )
    result = classifier.invoke(
        [
            SystemMessage(
                content=(
                    "Classify the email as exactly one of: "
                    "important, newsletter, personal, or spam."
                )
            ),
            HumanMessage(
                content=(
                    f"From: {state['sender']}\n"
                    f"Subject: {state['subject']}\n\n"
                    f"{state['body']}"
                )
            ),
        ]
    )
    parsed = EmailClassification.model_validate(result)
    return {"label": parsed.label, "reason": parsed.reason}


builder = StateGraph(ClassifierState)
builder.add_node("classify", classify_node)
builder.add_edge(START, "classify")
builder.add_edge("classify", END)
graph = builder.compile()


def classify_email(email: GmailMessage) -> EmailClassification:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY in a .env file before classifying email.")

    state = graph.invoke(
        {
            "sender": email.sender,
            "subject": email.subject,
            "body": email.body,
        }
    )
    return EmailClassification(label=state["label"], reason=state["reason"])
