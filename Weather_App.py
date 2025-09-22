import sys
import requests
from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,QLineEdit,QPushButton,QVBoxLayout)
from PyQt5.QtCore import Qt

class Weather_App(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("enter city name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("get weather",self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()


    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: Calibri;
            }
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperature_label{
                font-size: 70px;
            }
            QLabel#emoji_label{
                font-size: 100px;
                font-family: "Segoe UI Emoji";
            }
            QLabel#description_label{
                font-size: 50px;
            }
        """)

        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        My_api = "4efe0351265923b4f23f9d4b8605871f"
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={My_api}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            date = response.json()

            if date["cod"] == 200:
                self.Display_weather(date)
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.Display_error("Bad request:\nPlease check your input")
                case 401:
                    self.Display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.Display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.Display_error("Not found:\nCity not found")
                case 500:
                    self.Display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.Display_error("Bad Gateway:\nInvalid response from the server")
                case 503:
                    self.Display_error("Service Unavailable:\nServer is down")
                case 504:
                    self.Display_error("Gateway Timeout:\nNo response from the server")
                case _:
                    self.Display_error(f"HTTP error occurred:\n{http_error}")
        except requests.exceptions.ConnectionError:
            self.Display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.Display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
             self.Display_error("Too many Redirects:\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            self.Display_error(f"Request Error:\n{req_error}")


    def Display_error(self,message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def Display_weather(self, data):
        temperature_k =  data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.67
        weather_description = data["weather"][0]["description"]
        emoji = data["weather"][0]["id"]
        self.temperature_label.setText(f"{temperature_f:.0f}°f")
        self.description_label.setText(f"{weather_description}")
        self.emoji_label.setText(self.emoji_display(emoji))

    @staticmethod
    def emoji_display(weather_id):

        if 200 <= weather_id <= 232:
            return "⛈"
        elif 300 <= weather_id <= 321:
            return "🌦"
        elif 500 <= weather_id <= 531:
            return "🌧"
        elif 600 <= weather_id <= 622:
            return "❄"
        elif 701 <= weather_id <= 741:
            return "🌫"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "❤"
        elif weather_id == 800:
            return "☀"
        elif 801 <= weather_id <= 804:
            return "☁"
        else:
            return ""



if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = Weather_App()
    weather_app.show()
    sys.exit(app.exec_())
