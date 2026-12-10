from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    area: float = Field(..., gt=0, description="Площадь в квадратных метрах")
    rooms: int = Field(..., gt=0, description="Количество комнат")


class PredictionOutput(BaseModel):
    predicted_price: float = Field(..., description="Предсказанная цена")
