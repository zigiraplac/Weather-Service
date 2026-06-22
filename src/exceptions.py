class WeatherServiceError(Exception):
    pass


class InvalidAPIKeyError(WeatherServiceError):
    pass


class CityNotFoundError(WeatherServiceError):
    pass
