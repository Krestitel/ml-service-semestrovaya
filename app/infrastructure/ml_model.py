import os
from typing import Any

import joblib
from loguru import logger


class MLModel:
    _instance: Any = None

    @classmethod
    def load_model(cls) -> Any:
        if cls._instance is None:
            model_path = "ml_model/house_price_model.pkl"
            if not os.path.exists(model_path):
                logger.error(f"Файл модели не найден: {model_path}")
                raise FileNotFoundError(f"Model not found at {model_path}")

            cls._instance = joblib.load(model_path)
            logger.info("ML-модель успешно загружена")
        return cls._instance

    @classmethod
    def predict(cls, area: float, rooms: int) -> float:
        model = cls.load_model()
        prediction = model.predict([[area, rooms]])
        return float(prediction[0])
