"""
Main entry point for the Todo API application.
Run with: uvicorn main:app --reload
"""
from app.main import app

__all__ = ["app"]