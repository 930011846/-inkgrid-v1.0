from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .api.v1 import standards, upload, tasks, export

app = FastAPI(
    title=settings.app_name,
    version="2.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(standards.router, prefix="/api/v1", tags=["standards"])
app.include_router(upload.router, prefix="/api/v1", tags=["upload"])
app.include_router(tasks.router, prefix="/api/v1", tags=["tasks"])
app.include_router(export.router, prefix="/api/v1", tags=["export"])


@app.get("/")
async def root():
    return {"name": settings.app_name, "version": "2.0.0"}
