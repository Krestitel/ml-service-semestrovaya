from fastapi import Depends, FastAPI, HTTPException
from loguru import logger

from app.domain.models import PredictionInput, PredictionOutput
from app.infrastructure.ml_model import MLModel
from app.services.prediction_service import PredictionService

app = FastAPI(title="ML API Service", version="1.0.0")


# --- Dependency Injection ---
def get_ml_model() -> MLModel:
    return MLModel()


def get_prediction_service(model: MLModel = Depends(get_ml_model)) -> PredictionService:
    return PredictionService(model)


# --- Эндпоинты ---
@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/model-info")
def model_info() -> dict[str, str]:
    return {"name": "Linear Regression", "version": "1.0.0", "features": "area, rooms"}


@app.post("/predict", response_model=PredictionOutput)
def predict(
    data: PredictionInput, service: PredictionService = Depends(get_prediction_service)
) -> PredictionOutput:
    try:
        return service.predict(data)
    except Exception as e:
        logger.error(f"Ошибка при предсказании: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
