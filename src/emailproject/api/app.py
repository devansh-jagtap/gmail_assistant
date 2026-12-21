from fastapi import FastAPI

from emailproject.api.routes import router

app = FastAPI(
    title="Gmail AI Agent",
    description="AI-powered Gmail management application",
    version="1.0.0",
)

app.include_router(router)


def main() -> None:
    import uvicorn

    uvicorn.run("emailproject.api.app:app", reload=True)
