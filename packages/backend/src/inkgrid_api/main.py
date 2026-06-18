"""FastAPI 应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from inkgrid_api.api.v1.standards import router as standards_router
from inkgrid_api.api.v1.upload import router as upload_router
from inkgrid_api.api.v1.tasks import router as tasks_router
from inkgrid_api.api.v1.export import router as export_router

app = FastAPI(title="墨格 InkGrid API", version="2.0.0", docs_url="/docs", openapi_url="/openapi.json")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(standards_router, prefix="/api/v1", tags=["standards"])
app.include_router(upload_router, prefix="/api/v1", tags=["upload"])
app.include_router(tasks_router, prefix="/api/v1", tags=["tasks"])
app.include_router(export_router, prefix="/api/v1", tags=["export"])

@app.get("/")
async def root():
    return {"name": "墨格 InkGrid API", "version": "2.0.0"}
