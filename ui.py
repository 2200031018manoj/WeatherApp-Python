import os
import requests
from dotenv import load_dotenv
from PyQt5.QtWidgets import (
    QWidget,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QLabel
)

from PyQt5.QtCore import Qt

from api import get_weather_data


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()

        self.city_label = QLabel("Enter Your City", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)

        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Weather App")
        self.setMinimumSize(500, 600)

        # Layout
        self.vbox = QVBoxLayout(self)

        self.vbox.addWidget(self.city_label)
        self.vbox.addWidget(self.city_input)
        self.vbox.addWidget(self.get_weather_button)
        self.vbox.addWidget(self.temperature_label)
        self.vbox.addWidget(self.emoji_label)
        self.vbox.addWidget(self.description_label)

        self.setLayout(self.vbox)

        # Alignment
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # Object names
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        # Styling
        self.setStyleSheet("""
            QLabel, QPushButton {
                font-family: Calibri;
            }

            QLabel#city_label {
                font-size: 40px;
                font-style: italic;
            }

            QLineEdit#city_input {
                font-size: 30px;
                padding: 10px;
            }

            QPushButton#get_weather_button {
                font-size: 25px;
                font-weight: bold;
                padding: 10px;
            }

            QLabel#temperature_label {
                font-size: 75px;
            }

            QLabel#emoji_label {
                font-size: 100px;
                font-family: "Segoe UI Emoji";
            }

            QLabel#description_label {
                font-size: 40px;
            }
        """)

        # Button event
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):

        api_key = "7939a73e0746c4b078c5f7ea1118bf1c"

        city = self.city_input.text().strip()

        # Input validation
        if not city:
            self.display_error("Please enter a city name")
            return

        try:

            data = get_weather_data(city, api_key)

            if data.get("cod") == 200:
                self.display_weather(data)
            else:
                self.display_error("Unable to retrieve weather data")

        except requests.exceptions.HTTPError as http_error:

            if http_error.response is not None:

                status_code = http_error.response.status_code

                match status_code:

                    case 400:
                        self.display_error(
                            "Bad Request\nPlease check your city name"
                        )

                    case 401:
                        self.display_error(
                            "Unauthorized\nInvalid API key"
                        )

                    case 403:
                        self.display_error(
                            "Forbidden\nAccess is denied"
                        )

                    case 404:
                        self.display_error(
                            "City not found"
                        )

                    case 429:
                        self.display_error(
                            "Too Many Requests\nPlease try again later"
                        )

                    case 500:
                        self.display_error(
                            "Internal Server Error"
                        )

                    case 502:
                        self.display_error(
                            "Bad Gateway"
                        )

                    case 503:
                        self.display_error(
                            "Service Unavailable"
                        )

                    case 504:
                        self.display_error(
                            "Gateway Timeout"
                        )

                    case _:
                        self.display_error(
                            f"HTTP Error: {status_code}"
                        )

            else:
                self.display_error("HTTP Error")

        except requests.exceptions.ConnectionError:
            self.display_error(
                "Internet Connection Lost"
            )

        except requests.exceptions.Timeout:
            self.display_error(
                "Request Timed Out"
            )

        except requests.exceptions.TooManyRedirects:
            self.display_error(
                "Too Many Redirects"
            )

        except requests.exceptions.RequestException as request_error:
            self.display_error(
                f"Request Error\n{request_error}"
            )

        except KeyError:
            self.display_error(
                "Invalid weather data received"
            )

    def display_error(self, message):

        self.temperature_label.setStyleSheet(
            "font-size: 30px;"
        )

        self.temperature_label.setText(message)

        self.description_label.clear()
        self.emoji_label.clear()

    def display_weather(self, data):

        self.temperature_label.setStyleSheet(
            "font-size: 75px;"
        )

        # Temperature
        temperature_kelvin = data["main"]["temp"]
        temperature_celsius = temperature_kelvin - 273.15

        # Weather information
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        # Display
        self.temperature_label.setText(
            f"{temperature_celsius:.0f}°C"
        )

        self.description_label.setText(
            weather_description.capitalize()
        )

        self.emoji_label.setText(
            self.display_emoji(weather_id)
        )

    @staticmethod
    def display_emoji(weather_id):

        if 200 <= weather_id <= 232:
            return "⛈️"

        elif 300 <= weather_id <= 321:
            return "🌦️"

        elif 500 <= weather_id <= 531:
            return "🌧️"

        elif 600 <= weather_id <= 622:
            return "❄️"

        elif 700 <= weather_id <= 741:
            return "🌫️"

        elif weather_id == 762:
            return "🌋"

        elif weather_id == 771:
            return "💨"

        elif weather_id == 781:
            return "🌪️"

        elif weather_id == 800:
            return "☀️"

        elif 801 <= weather_id <= 804:
            return "☁️"

        else:
            return "🌍"