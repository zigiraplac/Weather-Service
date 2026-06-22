import logging
from src.exceptions import CityNotFoundError, InvalidAPIKeyError
from src.models import ForecastResponse
from src.providers import WeatherProvider

logger = logging.getLogger("weather_service")


class WeatherService:
    """Service to handle weather forecast operations."""

    def __init__(
        self, api_key: str = "VALID_SECRET", provider: WeatherProvider | None = None
    ) -> None:
        """Initialize the service with an API key and a decoupled data provider."""
        self.api_key = api_key
        # If no provider is given, default to None (or handle accordingly)
        self.provider = provider

    def get_forecast(self, city: str) -> ForecastResponse:
        """Retrieve the forecast for a given city."""
        logger.info("Processing forecast request for city: %s", city)

        # 1. Validate API Key
        if self.api_key != "VALID_SECRET":
            logger.error("Access denied: Invalid API key validation failure.")
            raise InvalidAPIKeyError("The provided API key is invalid.")

        # Safety check: Ensure a provider was actually injected
        if not self.provider:
            raise RuntimeError("No WeatherProvider has been configured.")

        # 2. Fetch data from our injected abstract contract
        data = self.provider.fetch_weather_data(city)
        if not data:
            logger.warning("Forecast failed: City '%s' not found in database.", city)
            raise CityNotFoundError(f"City '{city}' is not supported.")

        # 3. Form and return matching data package
        response = ForecastResponse(
            city=city, country="UK", temperature=data["temperature"]
        )

        logger.info("Successfully retrieved forecast for %s", city)
        return response
