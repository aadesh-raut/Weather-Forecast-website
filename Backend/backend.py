import requests
import os
from dotenv import load_dotenv

load_dotenv(".env")

API_KEY = os.getenv("OPENWEATHER_API_KEY")

url = "https://api.openweathermap.org/data/2.5/forecast"

def get_city(city):
    params = {
        "q" : city,
        "appid" : API_KEY,
        "units" : "metric"
    }

    res = requests.get(url, params = params)

    print("Status Code: ",res.status_code)
    print("Responce: ",res.json())

    if(res.status_code != 200):
        print("Error: ", res.json())
        return None
    
    data = res.json()

    Forecast_Data = []

    for item in data["list"]:
        forecast = {
            "Date_Time" : item["dt_txt"],
            "Temperature" : item["main"]["temp"],
            "Humidity" : item["main"]["humidity"],
            "Feels_Like" : item["main"]["feels_like"]
            "Description" : item["weather"][0]["description"] 
        }
        Forecast_Data.append(forecast)

    return Forecast_Data