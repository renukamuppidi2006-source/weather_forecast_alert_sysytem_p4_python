import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Create output folders if not exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("images", exist_ok=True)


def fetch_weather(city):
    """
    Fetch weather data from OpenWeatherMap API
    """
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print("❌ City not found")
            return None

        else:
            print("❌ API Error:", response.status_code)
            return None

    except requests.exceptions.RequestException as e:
        print("❌ Network Error:", e)
        return None


def analyze_weather(data):
    """
    Extract and analyze weather information
    """

    city = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    weather = data["weather"][0]["main"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    alerts = []

    # Alert Conditions
    if temperature >= 35:
        alerts.append("🔥 High Temperature Alert")

    if humidity >= 80:
        alerts.append("💧 High Humidity Alert")

    if wind_speed >= 10:
        alerts.append("🌪️ High Wind Alert")

    if weather.lower() in ["rain", "thunderstorm", "drizzle"]:
        alerts.append("🌧️ Rain Alert")

    result = {
        "City": city,
        "Temperature": temperature,
        "Humidity": humidity,
        "Pressure": pressure,
        "Weather": weather,
        "Description": description,
        "Wind Speed": wind_speed,
        "Alerts": ", ".join(alerts) if alerts else "No Alerts"
    }

    return result


def display_weather(result):
    """
    Display weather data
    """

    print("\n========== WEATHER REPORT ==========")
    print(f"City           : {result['City']}")
    print(f"Temperature    : {result['Temperature']} °C")
    print(f"Humidity       : {result['Humidity']} %")
    print(f"Pressure       : {result['Pressure']} hPa")
    print(f"Weather        : {result['Weather']}")
    print(f"Description    : {result['Description']}")
    print(f"Wind Speed     : {result['Wind Speed']} m/s")
    print(f"Alerts         : {result['Alerts']}")
    print("====================================")


def save_csv(result):
    """
    Save weather report as CSV
    """

    df = pd.DataFrame([result])

    filename = f"outputs/weather_report.csv"

    df.to_csv(filename, index=False)

    print(f"\n✅ CSV Report Saved: {filename}")


def save_text_report(result):
    """
    Save weather report as text file
    """

    report_path = "reports/weather_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("WEATHER FORECAST REPORT\n")
        file.write("========================\n\n")

        for key, value in result.items():
            file.write(f"{key}: {value}\n")

    print(f"✅ Text Report Saved: {report_path}")


def create_chart(result):
    """
    Create weather visualization chart
    """

    labels = ["Temperature", "Humidity", "Wind Speed"]
    values = [
        result["Temperature"],
        result["Humidity"],
        result["Wind Speed"]
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(labels, values)

    plt.title(f"Weather Analysis - {result['City']}")

    plt.ylabel("Values")

    image_path = f"images/weather_chart.png"

    plt.savefig(image_path)

    plt.close()

    print(f"✅ Chart Saved: {image_path}")


def main():

    print("====================================")
    print(" WEATHER FORECAST & ALERT SYSTEM ")
    print("====================================")

    city = input("\nEnter City Name: ")

    weather_data = fetch_weather(city)

    if weather_data:

        result = analyze_weather(weather_data)

        display_weather(result)

        save_csv(result)

        save_text_report(result)

        create_chart(result)

    else:
        print("❌ Failed to fetch weather data")


if __name__ == "__main__":
    main()