from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.core.database import engine, Base
from app.api.v1 import api_router
from app.schemas.response import error_response

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="A simple todo app with authentication",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],  # Adjust as needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _detail_to_message(detail) -> str:
    """Convert FastAPI exception detail (str or list) to a single error message."""
    if isinstance(detail, str):
        return detail
    if isinstance(detail, list):
        parts = []
        for item in detail:
            if isinstance(item, dict):
                loc = item.get("loc", [])
                msg = item.get("msg", "")
                loc_str = ".".join(str(x) for x in loc if x != "body")
                parts.append(f"{loc_str}: {msg}" if loc_str else msg)
            else:
                parts.append(str(item))
        return "; ".join(parts) if parts else "Validation error"
    return str(detail)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Format validation errors (422) as structured response."""
    body = error_response(
        error_message=_detail_to_message(exc.errors()),
        status_code=422,
    )
    return JSONResponse(status_code=422, content=body)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Format HTTPException as structured response."""
    body = error_response(
        error_message=_detail_to_message(exc.detail),
        status_code=exc.status_code,
    )
    return JSONResponse(status_code=exc.status_code, content=body)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    """Format unhandled exceptions as 500 structured response."""
    body = error_response(
        error_message="Internal server error",
        status_code=500,
    )
    return JSONResponse(status_code=500, content=body)


# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def read_root():
    from app.schemas.response import success_response
    return success_response(
        data={
            "message": "Welcome to the Todo API",
            "docs": "/docs",
            "version": "1.0.0",
        },
        status_code=200,
    )


@app.get("/health")
def health_check():
    from app.schemas.response import success_response
    return success_response(data={"status": "healthy"}, status_code=200)
