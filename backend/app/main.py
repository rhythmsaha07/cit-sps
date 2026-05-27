from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection
from app.api.routes import auth, crimes, suspects, fir, predict, analytics, chat


# Rate limiter — prevents someone from hammering your API
limiter = Limiter(key_func=get_remote_address)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Modern FastAPI way to run startup/shutdown code.
    Everything before yield = runs on startup.
    Everything after yield = runs on shutdown.
    """
    await connect_to_mongo()
    yield
    await close_mongo_connection()


# The main FastAPI application object
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered criminal investigation and suspect prediction platform",
    docs_url="/docs",    # Auto-generated API docs at /docs
    redoc_url="/redoc",  # Alternative docs at /redoc
    lifespan=lifespan,
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware
# Browsers enforce a security rule: JavaScript on domain A cannot call API on domain B
# unless domain B explicitly allows it. This is called CORS.
# The middleware below tells browsers: "yes, our frontend is allowed to call us."
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all route groups under versioned URL prefix
# /api/v1/ prefix means future versions (v2, v3) won't break existing clients
app.include_router(auth.router,      prefix="/api/v1/auth",      tags=["Auth"])
app.include_router(crimes.router,    prefix="/api/v1/crimes",    tags=["Crimes"])
app.include_router(suspects.router,  prefix="/api/v1/suspects",  tags=["Suspects"])
app.include_router(fir.router,       prefix="/api/v1/fir",       tags=["FIR"])
app.include_router(predict.router,   prefix="/api/v1/predict",   tags=["Predict"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Analytics"])
app.include_router(chat.router,      prefix="/api/v1/chat",      tags=["Chat"])


@app.get("/")
async def root():
    """Health check — confirms the server is running."""
    return {
        "status": "online",
        "system": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }