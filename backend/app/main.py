from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

import app.models  # noqa: F401 - enregistre les modèles SQLAlchemy
from app.core.config import settings
from app.core.exceptions import DomainError
from app.database.base import Base
from app.database.seed import seed_demo_data
from app.database.session import SessionLocal, engine
from app.routers import (
    auth,
    challenges,
    coaching,
    dashboard,
    gyms,
    health,
    live_classes,
    messaging,
    nutrition,
    subscriptions,
    users,
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    if settings.seed_demo_data:
        with SessionLocal() as db:
            seed_demo_data(db)
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API de gestion de salles de sport : coaching, abonnements, cours, défis et suivi santé.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(DomainError)
async def domain_error_handler(_: Request, exc: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "code": exc.error_code},
    )


@app.get(f"{settings.api_prefix}/status", tags=["Statut"])
def status() -> dict:
    return {"status": "ok", "app": settings.app_name, "environment": settings.environment}


for module in (
    auth,
    users,
    subscriptions,
    coaching,
    live_classes,
    gyms,
    challenges,
    health,
    nutrition,
    dashboard,
    messaging,
):
    app.include_router(module.router, prefix=settings.api_prefix)
