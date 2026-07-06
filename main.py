from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from api.routes import imagery, analysis, query, alerts

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("GeoSentinel AI starting...")
    yield
    logger.info("Shutting down...")

app = FastAPI(
    title="GeoSentinel AI",
    description="AI-powered remote sensing intelligence platform",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(imagery.router,  prefix="/api/v1")
app.include_router(analysis.router, prefix="/api/v1")
app.include_router(query.router,    prefix="/api/v1")
app.include_router(alerts.router,   prefix="/api/v1")

@app.get("/")
async def root():
    return {"service": "GeoSentinel AI", "version": "1.0.0", "status": "running", "docs": "/docs"}

@app.get("/health")
async def health():
    return {"status": "ok"}