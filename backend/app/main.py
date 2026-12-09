from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class HealthStatus(BaseModel):
    status: Literal["ok"] = "ok"
    model_ready: Literal[False] = False


app = FastAPI(title="DR Screening Research API", version="0.1.0")


@app.get("/api/v1/health")
def health() -> HealthStatus:
    return HealthStatus()


@app.post("/api/v1/screenings", status_code=503)
def create_screening() -> None:
    """Reserve the screening route until an evaluated model is available."""
    raise HTTPException(
        status_code=503,
        detail={
            "code": "MODEL_UNAVAILABLE",
            "message": "The screening model is not available.",
        },
    )
