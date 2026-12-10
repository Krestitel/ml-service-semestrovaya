from datetime import datetime

from pydantic import BaseModel, Field
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base


# --- Pydantic модели для API ---
class PredictionInput(BaseModel):
    area: float = Field(..., gt=0, description="Площадь в квадратных метрах")
    rooms: int = Field(..., gt=0, description="Количество комнат")


class PredictionOutput(BaseModel):
    predicted_price: float = Field(..., description="Предсказанная цена")


# --- SQLAlchemy модели для БД ---
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    predictions = relationship("Prediction", back_populates="user")


class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    input_data = Column(String)  # Сохраняем JSON в виде строки
    prediction = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="predictions")
