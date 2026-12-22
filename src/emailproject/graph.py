import os

from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph

from emailproject.agents.classifier import classify_email_node
from emailproject.agents.researcher import research_node
from emailproject.agents.responder import email_reply_node
from emailproject.models import (
    EmailClassification,
    EmailReply,
    GmailMessage,
    WebResearch,
)
from emailproject.state import EmailAgentState, ResearchState, ResponderState


classifier_builder = StateGraph(EmailAgentState)
classifier_builder.add_node("classify_email", classify_email_node)
classifier_builder.add_edge(START, "classify_email")
classifier_builder.add_edge("classify_email", END)
email_graph = classifier_builder.compile()

research_builder = StateGraph(ResearchState)
research_builder.add_node("research_web", research_node)
research_builder.add_edge(START, "research_web")
research_builder.add_edge("research_web", END)
research_graph = research_builder.compile()


reply_builder = StateGraph(ResponderState)
reply_builder.add_node("email_reply", email_reply_node)
reply_builder.add_edge(START, "email_reply")
reply_builder.add_edge("email_reply", END)
reply_graph = reply_builder.compile()


def classify_email(email: GmailMessage) -> EmailClassification:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY in a .env file before classifying email.")

    state = email_graph.invoke({"email": email})
    return EmailClassification.model_validate(state["classification"])


def research_web(query: str) -> WebResearch:
    state = research_graph.invoke({"query": query})
    return WebResearch.model_validate(state["research"])


def email_reply(
    email: GmailMessage,
    classification: EmailClassification | None = None,
    research: WebResearch | None = None,
) -> EmailReply:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY in a .env file before drafting a reply.")

    input_state: ResponderState = {"email": email}
    if classification is not None:
        input_state["classification"] = classification
    if research is not None:
        input_state["research"] = research

    state = reply_graph.invoke(input_state)
    return EmailReply.model_validate(state["reply"])