import requests
import os
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import io
import base64
import pandas as pd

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
            "Feels_Like" : item["main"]["feels_like"],
            "Description" : item["weather"][0]["description"] 
        }
        Forecast_Data.append(forecast)

    return Forecast_Data

def create_dataframe(forecast_data):
    if not forecast_data:
        print("Error !!!!")
        return None
    df = pd.DataFrame(forecast_data)
    df["Date_Time"] = pd.to_datetime(df["Date_Time"])
    return df


def get_daily_summary(df):
    if df is None :
        print("Error!!!")
        return None

    df["Date"] = df["Date_Time"].dt.date
    daily_data = df.groupby("Date")
    daily_summary = daily_data.agg({
        "Temperature":["mean","max","min"],
        "Humidity": ["mean","max","min"]
    })
    return daily_summary

def plot_temp(daily_summary):
    fig_temp = plt.figure()

    plt.plot(daily_summary.index,daily_summary["Temperature"]["mean"], marker = "o", linestyle = "dotted", label = "Average")
    plt.plot(daily_summary.index,daily_summary["Temperature"]["max"], marker = "x", linestyle = "dashed", label = "Maximum")
    plt.plot(daily_summary.index,daily_summary["Temperature"]["min"], marker = "v", linestyle = "solid", label = "Minimum")
    plt.xlabel("Date")
    plt.ylabel("Temperature (Deg. C)")
    plt.title("Daily Temperature Analysis")
    plt.legend()
    plt.tight_layout()
    
    return fig_temp

def plot_humidity(daily_summary):
    fig_humidity = plt.figure()

    plt.plot(daily_summary.index, daily_summary["Humidity"]["mean"], marker = "o", linestyle = "dotted", label = "Average")
    plt.plot(daily_summary.index, daily_summary["Humidity"]["max"], marker = "x", linestyle = "dashed", label = "Maximum")
    plt.plot(daily_summary.index, daily_summary["Humidity"]["min"], marker = "v", linestyle = "solid", label = "Minimum")
    plt.xlabel("Date")
    plt.ylabel("Humidity (%)")
    plt.title("Daily Humidity Analysis")
    plt.legend()
    plt.tight_layout()

    return fig_humidity

def fig_to_base64(fig):

    buffer = io.BytesIO()  # create an in-memory buffer 

    fig.savefig(buffer, format = "png", bbox_inches = "tight") # save the figure into buffer in png format

    buffer.seek(0) # move the buffer-pointer to the begining

    image_bytes = buffer.getvalue() # read the image byte

    encoded_image = base64.b64encode(image_bytes) # encode the bytes using base64

    image_string = encoded_image.decode("utf-8") # convert the encoded image into UTF-8 string

    plt.close(fig) # close figure and buffer
    buffer.close()

    return image_string # return the base64 string