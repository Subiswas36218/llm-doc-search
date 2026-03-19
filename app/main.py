from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="LLM Document Search API")

app.include_router(router)