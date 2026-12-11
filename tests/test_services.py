from app.domain.models import PredictionInput
from app.services.prediction_service import PredictionService


def test_prediction_service() -> None:
    service = PredictionService()
    input_data = PredictionInput(area=50, rooms=2)
    result = service.predict(input_data)
    assert result.predicted_price > 0
