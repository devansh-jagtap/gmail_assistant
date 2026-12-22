# Email Assistant

A Python-only email agent project built with LangGraph. It currently includes
email classification and a Tavily-powered web researcher. A response-drafting
agent will be added next.

## Setup

```powershell
uv sync
```

Set `OPENAI_API_KEY` and `TAVILY_API_KEY` in `.env`. Never commit `.env`.

## Classify an email

```powershell
uv run emailproject --sender "sender@example.com" --subject "Hello" --body "Email text"
```

The command prints the classification as JSON. It does not send or modify email.

## Search the web

The researcher runs as its own LangGraph workflow. It accepts an explicit search
query and returns ranked results with titles, URLs, snippets, and relevance scores:

```python
from emailproject.graph import research_web

results = research_web("latest FIFA World Cup news")
print(results.model_dump_json(indent=2))
```

You can also run it from the terminal:

```powershell
uv run research_web "latest FIFA World Cup news"
```

Provide a search query; titles, URLs, content, and scores are returned by Tavily.
Pass only a focused query to web search; avoid including private email content.

## Project layout

- `src/emailproject/agents/`: individual agent modules
- `src/emailproject/graph.py`: LangGraph workflow and public invocation function
- `src/emailproject/state.py`: shared workflow state
- `src/emailproject/models.py`: shared input and output models
- `tests/`: focused workflow tests
