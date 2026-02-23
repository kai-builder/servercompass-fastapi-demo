import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

load_dotenv()

app = FastAPI(title="ServerCompass FastAPI Demo")

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

PUBLIC_KEYS = ["APP_NAME", "API_URL", "ENVIRONMENT", "VERSION"]


def get_public_envs() -> list[dict]:
    return [
        {"key": key, "value": os.getenv(key, "Not set")}
        for key in PUBLIC_KEYS
    ]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    envs = get_public_envs()
    app_name = os.getenv("APP_NAME", "ServerCompass FastAPI Demo")
    return templates.TemplateResponse(
        request,
        "home.html",
        {"title": app_name, "envs": envs},
    )


@app.get("/api/env")
async def api_env():
    return {"envs": get_public_envs()}


@app.get("/health")
async def health():
    return {"status": "ok", "service": "servercompass-fastapi-demo"}
