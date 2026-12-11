from app.domain.models import PredictionInput
from app.infrastructure.ml_model import MLModel
from app.services.prediction_service import PredictionService


def test_prediction_service() -> None:
    # Создаем модель и передаем её в сервис (внедрение зависимости)
    model = MLModel()
    service = PredictionService(model)

    input_data = PredictionInput(area=50, rooms=2)
    result = service.predict(input_data)

    assert result.predicted_price > 0
