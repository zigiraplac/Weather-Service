import pytest
from src.exceptions import CityNotFoundError, InvalidAPIKeyError
from src.models import ForecastResponse
from src.providers import MockWeatherProvider
from src.service import WeatherService


@pytest.fixture
def mock_provider() -> MockWeatherProvider:
    """Fixture to provide a shared MockWeatherProvider instance."""
    return MockWeatherProvider()


@pytest.fixture
def weather_service(mock_provider: MockWeatherProvider) -> WeatherService:
    """Fixture to provide a configured WeatherService with an injected provider."""
    return WeatherService(api_key="VALID_SECRET", provider=mock_provider)


def test_get_forecast_for_valid_city(weather_service: WeatherService) -> None:
    """Test that our service can successfully request a forecast."""
    result = weather_service.get_forecast("London")
    assert isinstance(result, ForecastResponse)
    assert result.city == "London"


def test_get_forecast_invalid_api_key(mock_provider: MockWeatherProvider) -> None:
    """Test that an invalid API key immediately raises an InvalidAPIKeyError."""
    bad_service = WeatherService(api_key="INVALID_KEY_123", provider=mock_provider)
    with pytest.raises(InvalidAPIKeyError):
        bad_service.get_forecast("London")


def test_get_forecast_raises_city_not_found_error(
    weather_service: WeatherService,
) -> None:
    """Test that requesting an unknown city raises CityNotFoundError."""
    with pytest.raises(CityNotFoundError):
        weather_service.get_forecast("Atlantis")


def test_service_uses_injected_provider_successfully(
    mock_provider: MockWeatherProvider,
) -> None:
    """Test that WeatherService calls the injected provider to fetch data."""
    service = WeatherService(api_key="VALID_SECRET", provider=mock_provider)
    result = service.get_forecast("London")
    assert result.city == "London"
    assert result.temperature == 15.0
