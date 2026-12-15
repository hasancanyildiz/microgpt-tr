import random
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, Query, Request

from .cli import generate_name, load_model


MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "adam.json"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = load_model(MODEL_PATH)
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/generate")
def generate(
    request: Request,
    n: Annotated[int, Query(ge=1, le=50)] = 10,
    temperature: Annotated[float, Query(ge=0.1, le=2.0)] = 0.5,
    seed: int = 42,
) -> list[str]:
    model = request.app.state.model
    rng = random.Random(seed)

    return [generate_name(model, rng, temperature) for _ in range(n)]