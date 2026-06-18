"""FastAPI application that generates checksums for input text."""

from __future__ import annotations

import hashlib

from fastapi import FastAPI
from pydantic import BaseModel, Field

PARTICIPANT_NAME = "Magham Sai Dhanush"

app = FastAPI(
    title="Python Checksum API",
    description=(
        "A simple FastAPI service with a POST endpoint that accepts JSON and "
        "returns a checksum for the provided text."
    ),
    version="1.0.0",
)


# GitHub Copilot: Generate a Pydantic model for a JSON request body with one field named 'text'.
class GenerateRequest(BaseModel):
    """Request model for checksum generation."""

    text: str = Field(..., min_length=1, description="Text to hash into a checksum")


class GenerateResponse(BaseModel):
    """Response model containing the generated checksum."""

    checksum: str


def generate(text: str) -> str:
    """Return a SHA-256 checksum for the given text."""

    # UTF-8 encoding makes checksum generation deterministic for string input.
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@app.get("/", summary="Welcome endpoint")
def welcome() -> dict[str, str]:
    """Return a welcome note including participant name."""

    return {
        "message": (
            "Welcome to the Python Checksum API. "
            f"Built by participant: {PARTICIPANT_NAME}."
        )
    }


# GitHub Copilot: Create a FastAPI POST endpoint that accepts JSON {"text": "..."}
# and returns a checksum generated from the provided text using generate().
@app.post("/generate", response_model=GenerateResponse, summary="Generate text checksum")
def generate_checksum(payload: GenerateRequest) -> GenerateResponse:
    """Accept input JSON and return checksum of payload.text."""

    checksum = generate(payload.text)
    return GenerateResponse(checksum=checksum)
