from src.models import ForecastResponse


class WeatherService:
    def get_forecast(self, city: str) -> ForecastResponse:
        return ForecastResponse(city=city, country="UK", temperature=22.5)
