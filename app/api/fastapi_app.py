from fastapi import FastAPI, HTTPException
from loguru import logger

from app.domain.models import PredictionInput, PredictionOutput
from app.services.prediction_service import PredictionService

app = FastAPI(title="ML API Service", version="1.0.0")
prediction_service = PredictionService()


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/model-info")
def model_info() -> dict[str, str]:
    return {"name": "Linear Regression", "version": "1.0.0", "features": "area, rooms"}


@app.post("/predict", response_model=PredictionOutput)
def predict(data: PredictionInput) -> PredictionOutput:
    try:
        return prediction_service.predict(data)
    except Exception as e:
        logger.error(f"Ошибка при предсказании: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
