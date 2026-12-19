"""FastAPI web application deployed via Jenkins CI/CD."""

import os
import platform
import socket
from datetime import datetime, timezone

from fastapi import FastAPI

APP_NAME = os.getenv("APP_NAME", "python-webapp")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
APP_ENV = os.getenv("APP_ENV", "production")

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Python web app built, tested, and deployed by a local Dockerized Jenkins pipeline.",
)


@app.get("/")
def read_root() -> dict[str, str]:
    """Return service status and available endpoints."""
    return {
        "service": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "status": "running",
        "docs_url": "/docs",
        "health_url": "/health",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Liveness and readiness probe endpoint."""
    return {
        "status": "ok",
        "version": APP_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/info")
def system_info() -> dict[str, str]:
    """Return runtime metadata for deployment verification."""
    return {
        "service": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "hostname": socket.gethostname(),
        "python_version": platform.python_version(),
    }


@app.get("/api/greet/{name}")
def greet(name: str) -> dict[str, str]:
    """Return a greeting for the given name."""
    return {
        "message": f"Hello, {name}! Deployed via Jenkins CI/CD.",
        "version": APP_VERSION,
    }
