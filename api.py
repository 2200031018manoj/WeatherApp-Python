import requests


def get_weather_data(city, api_key):
    """
    Fetch weather data for a given city from OpenWeatherMap API.
    """

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key
    }

    response = requests.get(url, params=params, timeout=10)

    response.raise_for_status()

    return response.json()