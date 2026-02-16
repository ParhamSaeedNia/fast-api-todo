from datetime import datetime, timezone
from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """Structured API response for all endpoints."""

    success: bool = Field(..., description="Whether the request succeeded")
    data: Optional[T] = Field(None, description="Response payload when success is true")
    errorMessage: Optional[str] = Field(None, description="Error message when success is false")
    statusCode: int = Field(..., description="HTTP status code")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="Response timestamp in UTC",
    )


def _timestamp_iso() -> str:
    """Current UTC time as ISO format string (JSON-serializable)."""
    return datetime.now(timezone.utc).isoformat()


def success_response(data: Any, status_code: int = 200) -> dict:
    """Build a successful API response."""
    return {
        "success": True,
        "data": data,
        "errorMessage": None,
        "statusCode": status_code,
        "timestamp": _timestamp_iso(),
    }


def error_response(error_message: str, status_code: int) -> dict:
    """Build an error API response (JSON-serializable for exception handlers)."""
    return {
        "success": False,
        "data": None,
        "errorMessage": error_message,
        "statusCode": status_code,
        "timestamp": _timestamp_iso(),
    }
