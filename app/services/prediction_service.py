from loguru import logger

from app.domain.models import PredictionInput, PredictionOutput
from app.infrastructure.ml_model import MLModel


class PredictionService:
    def __init__(self, model: MLModel):
        self.model = model

    def predict(self, data: PredictionInput) -> PredictionOutput:
        logger.info(f"Запрос на предсказание: area={data.area}, rooms={data.rooms}")
        predicted_price = self.model.predict(data.area, data.rooms)
        logger.info(f"Результат предсказания: {predicted_price}")
        return PredictionOutput(predicted_price=predicted_price)
