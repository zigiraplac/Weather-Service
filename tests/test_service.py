from src.service import WeatherService
from src.models import ForecastResponse


def test_get_forecast_for_valid_city() -> None:
    service = WeatherService()
    result = service.get_forecast(city="London")

    assert isinstance(result, ForecastResponse)
    assert result.city == "London"
