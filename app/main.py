
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "ticket_router_model.pkl"

app = FastAPI(
    title="Ticket Router API",
    description="Automatically classifies support tickets into queues.",
    version="1.0.0"
)

model = None


@app.on_event("startup")
def load_model():
    global model

    if not MODEL_PATH.exists():
        raise RuntimeError(f"Model not found: {MODEL_PATH}")

    model = joblib.load(MODEL_PATH)


class TicketRequest(BaseModel):
    subject: str = Field(min_length=1)
    description: str = Field(min_length=1)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict_ticket(ticket: TicketRequest):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    text = f"{ticket.subject} {ticket.description}".strip()

    prediction = model.predict([text])[0]

    return {
        "predicted_queue": prediction
    }
