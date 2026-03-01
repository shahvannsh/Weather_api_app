import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel(self)
        self.city_input = QLineEdit(self)
        self.city_input.setPlaceholderText("Enter city name")
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.descripition_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App API")
        self.setGeometry(600, 400, 300, 200)

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        self.get_weather_button.clicked.connect(self.get_weather)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.descripition_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.descripition_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setPlaceholderText("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.descripition_label.setObjectName("description_label")

        self.setStyleSheet("""
        QLabel, QPushButton {
            font-family: Calibri;
            font-weight: bold;
        }
        QLabel#city_label {
            font-size: 40px;
            font-style: italic;
        }
        QLineEdit#city_input {
            font-size: 18px;
            padding: 10px;
            border-radius: 10px;
        }
        QPushButton#get_weather_button {
            font-size: 24px;
            padding: 12px;
            border-radius: 12px;
            color: #ffffff;
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4facfe, stop:1 #00f2fe);
            border: 2px solid #0b63d6;
        }
        QPushButton#get_weather_button:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #66b7ff, stop:1 #33eaff);
        }
        QPushButton#get_weather_button:pressed {
            background: #0b63d6;
        }
        QLabel#temperature_label {
            font-size: 75px;
            }
        QLabel#emoji_label {
            font-size: 100px;
            font-family: "Segoe UI Emoji", sans-serif;
            }
        QLabel#emoji_label {
            font-size: 100px;
            font-family: "Segoe UI Emoji", sans-serif;
            }
        QLabel#description_label {
            font-size: 50px;
            }
        """)

    def get_weather(self):
        api__key: str = "803067a1a775ed9353461efa15d37aee"
        city = self.city_input.text()
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api__key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 404:
                    self.display_error("City Not Found\n The requested resource could not be found.")
                case 401:
                    self.display_error("Unauthorized\n Authentication is required and has failed or has not yet been provided.")
                case 400:
                    self.display_error("Bad Request\n The server could not understand the request due to invalid syntax.")
                case 500:
                    self.display_error("Internal Server Error")
                case 403:
                    self.display_error("Forbidden\n The client does not have access rights to the content.")
                case 503:
                    self.display_error("Service Unavailable\n The server is not ready to handle the request.")
                case 504:
                    self.display_error("Gateway Timeout\n The server is acting as a gateway and cannot get a response in time.")
                case _:
                    self.display_error(f"HTTP Error: {response.status_code}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error\n Failed to establish a connection to the server.")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error\n The request timed out while trying to connect to the server.")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too Many Redirects\n The request was redirected too many times.")
        except requests.exceptions.RequestException:
            self.display_error("An error occurred while handling the request.")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 20px; color: red;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.descripition_label.clear()

    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 75px;")
        temp_kelvin = data["main"]["temp"]
        temp_celsius = temp_kelvin - 273.15
        self.temperature_label.setText(f"{temp_celsius:.0f}°C")
        weather_id = data["weather"][0]["id"]

        self.emoji_label.setText(self.get_weather_emoji(weather_id))

        weather_description = data["weather"][0]["description"]
        self.descripition_label.setText(weather_description)

    def get_weather_emoji(self, weather_id):
        match weather_id:
            case 200 | 201 | 202 | 210 | 211 | 212 | 221 | 230 | 231 | 232:
                return "⛈️"
            case 300 | 301 | 302 | 310 | 311 | 312 | 313 | 314 | 321:
                return "🌧️"
            case 500 | 501 | 502 | 503 | 504:
                return "🌦️"
            case 511:
                return "❄️"
            case 520 | 521 | 522 | 531:
                return "🌧️"
            case _ if 600 <= weather_id <= 622:
                return "❄️"
            case _ if 701 <= weather_id < 741:
                return "🌫️"
            case _ if weather_id == 762:
                return "🌋"
            case _ if weather_id == 771:
                return "🌬️"
            case _ if weather_id == 781:
                return "🌪️"
            case _ if weather_id == 800:
                return "☀️"
            case _ if 801 <= weather_id <= 803:
                return "☁️"
            case _:
                return ""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())