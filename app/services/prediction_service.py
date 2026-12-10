from loguru import logger

from app.domain.models import PredictionInput, PredictionOutput
from app.infrastructure.ml_model import MLModel


class PredictionService:
    def predict(self, data: PredictionInput) -> PredictionOutput:
        logger.info(f"Запрос на предсказание: area={data.area}, rooms={data.rooms}")
        predicted_price = MLModel.predict(data.area, data.rooms)
        logger.info(f"Результат предсказания: {predicted_price}")
        return PredictionOutput(predicted_price=predicted_price)
