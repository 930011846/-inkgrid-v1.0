"""FastAPI 应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from inkgrid_api.api.v1.schools import router as schools_router
from inkgrid_api.api.v1.upload import router as upload_router

app = FastAPI(title="墨格 InkGrid API", version="2.0.0", docs_url="/docs", openapi_url="/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(schools_router, prefix="/api/v1")
app.include_router(upload_router, prefix="/api/v1")

@app.get("/health")
async def health():
    return {"status": "ok", "version": "2.0.0"}

@app.get("/")
async def root():
    return {"name": "墨格 InkGrid API", "version": "2.0.0"}
