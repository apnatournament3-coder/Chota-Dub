from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_health import router as health_router
from app.api.routes_projects import router as projects_router
from app.api.routes_jobs import router as jobs_router
from app.api.routes_media import router as media_router
from app.api.routes_worker import router as worker_router
from app.core.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")

# Tighten origins before production deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")
app.include_router(projects_router, prefix="/api")
app.include_router(jobs_router, prefix="/api")
app.include_router(media_router, prefix="/api")
app.include_router(worker_router, prefix="/api")


@app.get("/")
def root():
    return {"app": settings.app_name, "status": "starting", "docs": "/docs"}
