"""FastAPI main application entrypoint for Smart Expense Tracker API."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.routes import router
from src.utils import DataCorruptionError

app = FastAPI(
    title="Smart Expense Tracker API",
    description="Production-quality REST API for tracking expenses using file-based JSON storage.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.exception_handler(DataCorruptionError)
async def data_corruption_handler(request: Request, exc: DataCorruptionError):
    """Global exception handler for JSON data storage corruption errors."""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": f"Data storage error: {str(exc)}"},
    )


app.include_router(router)
