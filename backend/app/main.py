"""
KajarnakAI — Backend API Principal
Plateforme de Chatbots Intelligents
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api import chat, bots, analytics, auth, integrations
from app.core.config import settings
from app.core.database import engine, Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager — startup & shutdown"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("KajarnakAI Backend demarre avec succes")
    yield
    await engine.dispose()
    print("KajarnakAI Backend arrete")


app = FastAPI(
    title="KajarnakAI",
    description="Plateforme de Chatbots Intelligents pour entreprises",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentification"])
app.include_router(bots.router, prefix="/api/bots", tags=["Chatbots"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(integrations.router, prefix="/api/integrations", tags=["Integrations"])


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "KajarnakAI", "version": "1.0.0"}
