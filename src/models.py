from dataclasses import dataclass


@dataclass(frozen=True)
class ForecastResponse:
    city: str
    country: str
    temperature: float
