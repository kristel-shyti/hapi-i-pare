"""
Universal FastAPI Server for Sharing & Deploying Your ML/AI Model
-----------------------------------------------------------------
Works out-of-the-box in DEMO MODE so you can deploy immediately and
send a working link to your project partner. Once verified, uncomment
Option A, B, or C below to plug in your actual saved model.
"""

from typing import List, Optional, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

# ---------------------------------------------------------------------------
# 1. Initialize FastAPI App & Enable CORS (so any frontend can call it)
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Project Model API",
    description="Live interactive API for testing and sharing our project model.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows your partner's frontend or browser to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# 2. Define Request & Response Schemas
# ---------------------------------------------------------------------------
class PredictionRequest(BaseModel):
    """
    Flexible input schema: supports numeric feature arrays, text prompts,
    or both depending on your model type.
    """
    features: Optional[List[float]] = Field(
        default=[5.1, 3.5, 1.4, 0.2],
        description="Numeric input features (for tabular / scikit-learn / PyTorch models).",
    )
    text: Optional[str] = Field(
        default="This project is turning out awesome!",
        description="Text input (for NLP / Hugging Face / LLM models).",
    )


class PredictionResponse(BaseModel):
    mode: str
    prediction: Any
    confidence: Optional[float] = None
    details: Dict[str, Any] = {}


# ---------------------------------------------------------------------------
# 3. Load Your Model Once at Startup
# ---------------------------------------------------------------------------
MODEL_MODE = "demo"
model = None

try:
    # === OPTION A: Scikit-Learn / Joblib (.pkl or .joblib) ===
    # import joblib
    # model = joblib.load("model.joblib")
    # MODEL_MODE = "sklearn"

    # === OPTION B: PyTorch (.pt or .pth) ===
    # import torch
    # model = torch.load("model.pt", map_location="cpu")
    # model.eval()
    # MODEL_MODE = "pytorch"

    # === OPTION C: Hugging Face Pipeline ===
    # from transformers import pipeline
    # model = pipeline("sentiment-analysis")
    # MODEL_MODE = "huggingface"

    pass
except Exception as e:
    print(f"Warning: Could not load custom model ({e}). Falling back to demo mode.")
    MODEL_MODE = "demo"


# ---------------------------------------------------------------------------
# 4. API Routes
# ---------------------------------------------------------------------------
@app.get("/")
def health_check():
    """Quick status check so you and your partner know the server is live."""
    return {
        "status": "online",
        "mode": MODEL_MODE,
        "interactive_docs": "/docs",
        "message": "Open /docs in your browser to test predictions interactively!",
    }


@app.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest):
    """Run inference using your loaded model (or demo logic if none is attached yet)."""
    try:
        # --- DEMO MODE (Works immediately with zero extra files) ---
        if MODEL_MODE == "demo":
            if payload.features:
                score = round(sum(payload.features) / len(payload.features), 4)
                label = "Class A (High)" if score >= 2.5 else "Class B (Low)"
                return PredictionResponse(
                    mode="demo",
                    prediction=label,
                    confidence=0.92,
                    details={
                        "received_features": payload.features,
                        "mean_value": score,
                        "note": "Running in demo mode. Uncomment your model loader in app.py when ready.",
                    },
                )
            return PredictionResponse(
                mode="demo",
                prediction="Positive",
                confidence=0.95,
                details={"received_text": payload.text},
            )

        # --- OPTION A: Scikit-Learn Inference ---
        if MODEL_MODE == "sklearn":
            if not payload.features:
                raise HTTPException(status_code=400, detail="'features' list is required.")
            pred = model.predict([payload.features])[0]
            return PredictionResponse(
                mode="sklearn",
                prediction=pred.item() if hasattr(pred, "item") else pred,
                details={"received_features": payload.features},
            )

        # --- OPTION B: PyTorch Inference ---
        if MODEL_MODE == "pytorch":
            import torch
            if not payload.features:
                raise HTTPException(status_code=400, detail="'features' list is required.")
            with torch.no_grad():
                tensor_in = torch.tensor([payload.features], dtype=torch.float32)
                output = model(tensor_in)
                pred = output.squeeze().tolist()
            return PredictionResponse(
                mode="pytorch",
                prediction=pred,
                details={"received_features": payload.features},
            )

        # --- OPTION C: Hugging Face Inference ---
        if MODEL_MODE == "huggingface":
            if not payload.text:
                raise HTTPException(status_code=400, detail="'text' string is required.")
            result = model(payload.text)[0]
            return PredictionResponse(
                mode="huggingface",
                prediction=result["label"],
                confidence=round(float(result["score"]), 4),
                details={"received_text": payload.text},
            )

    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference failed: {str(exc)}")


# ---------------------------------------------------------------------------
# 5. Local Entrypoint (for running `python app.py` directly)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)