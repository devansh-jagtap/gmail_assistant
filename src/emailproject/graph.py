import os

from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph

from emailproject.agents.classifier import classify_email_node
from emailproject.agents.researcher import research_node
from emailproject.models import EmailClassification, GmailMessage, WebResearch
from emailproject.state import EmailAgentState, ResearchState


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


def classify_email(email: GmailMessage) -> EmailClassification:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Set OPENAI_API_KEY in a .env file before classifying email.")

    state = email_graph.invoke({"email": email})
    return EmailClassification.model_validate(state["classification"])


def research_web(query: str) -> WebResearch:
    state = research_graph.invoke({"query": query})
    return WebResearch.model_validate(state["research"])
