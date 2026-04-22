import json
from functools import lru_cache
from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.services.predictor import predictor_service

router = APIRouter()
templates = Jinja2Templates(directory="templates")

_LABELS_PATH = Path("app/data/labels.json")


@lru_cache(maxsize=1)
def _load_labels() -> dict:
    with open(_LABELS_PATH, encoding="utf-8") as f:
        return json.load(f)


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    options = predictor_service.get_options()
    labels = _load_labels()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"options": options, "labels": labels},
    )
