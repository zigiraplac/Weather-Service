import pytest
from src.service import WeatherService
from src.models import ForecastResponse
from src.exceptions import InvalidAPIKeyError
from src.exceptions import CityNotFoundError


def test_get_forecast_for_valid_city() -> None:
    service = WeatherService()
    result = service.get_forecast(city="London")

    assert isinstance(result, ForecastResponse)
    assert result.city == "London"


def test_get_forecast_invalid_api_key() -> None:
    bad_service = WeatherService(api_key="INVALID_KEY_123")

    with pytest.raises(InvalidAPIKeyError):
        bad_service.get_forecast("London")


def test_get_forecast_city_not_found() -> None:
    # Arrange
    service = WeatherService(api_key="VALID_SECRET")

    # Act & Assert
    with pytest.raises(CityNotFoundError):
        service.get_forecast("Ankara")
