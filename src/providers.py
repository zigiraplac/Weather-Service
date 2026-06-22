from abc import ABC, abstractmethod


class WeatherProvider(ABC):
    """Abstract Base Class representing a weather data contract."""

    @abstractmethod
    def fetch_weather_data(self, city: str) -> dict[str, float]:
        """Fetch raw weather data for a given city from the source.

        Args:
            city: The name of the target city.

        Returns:
            A dictionary containing weather attributes (e.g., {"temperature": 15.0}).
        """
        pass


class MockWeatherProvider(WeatherProvider):
    """Concrete mock implementation of the WeatherProvider for testing."""

    def __init__(self) -> None:
        self._mock_database = {
            "istanbul": {"temperature": 22.5},
            "london": {"temperature": 15.0},
        }

    def fetch_weather_data(self, city: str) -> dict[str, float]:
        """Retrieve predefined mock responses for known city strings."""
        city_lower = city.lower()
        # If the city isn't supported, return an empty dict
        # Our service will catch this empty dict and throw a CityNotFoundError
        return self._mock_database.get(city_lower, {})
