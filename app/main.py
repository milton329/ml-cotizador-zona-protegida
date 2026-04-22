from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.services.predictor import predictor_service
from app.api.routes import views, cotizacion


@asynccontextmanager
async def lifespan(app: FastAPI):
    predictor_service.load(settings.models_dir)
    yield


app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(views.router)
app.include_router(cotizacion.router, prefix="/api")
