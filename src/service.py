from src.models import ForecastResponse
from src.exceptions import InvalidAPIKeyError, CityNotFoundError
import logging

logger = logging.getLogger("weather_service")


class WeatherService:
    def __init__(self, api_key: str = "VALID_SECRET") -> None:
        self.api_key = api_key
        self._mock_data = {
            "istanbul": {"temperature": 22.5},
            "london": {"temperature": 15.0},
        }

    def get_forecast(self, city: str) -> ForecastResponse:
        logger.info(f"Fetching weather forecast for {city}")
        if self.api_key != "VALID_SECRET":
            logger.error("Access denied: Invalid API Key")
            raise InvalidAPIKeyError("The provided API key is invalid.")

        city_lower = city.lower()

        if city_lower not in self._mock_data:
            logger.warning(f"Forecast Failed: City {city} not found in database")
            raise CityNotFoundError("City not found in database")

        self._mock_data[city_lower]

        result = ForecastResponse(city=city, country="UK", temperature=22.5)
        logger.info(f"Returning weather forecast for {city}")
        return result
