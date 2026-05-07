import streamlit as st
import requests
import os
from dotenv import load_dotenv
import pandas as pd
import matplotlib.pyplot as plt

load_dotenv()

API_KEY = os.getenv("API_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

st.set_page_config(page_title="Weather Dashboard", layout="wide")

st.title("🌦️ Weather Forecast Dashboard")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if not API_KEY:
        st.error("API Key not found")
    
    else:

        current_url = f"{CURRENT_URL}?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(current_url)

        if response.status_code == 200:

            data = response.json()

            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]
            weather = data["weather"][0]["description"]

            lat = data["coord"]["lat"]
            lon = data["coord"]["lon"]

            st.subheader(f"📍 Weather in {city}")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("🌡 Temperature", f"{temp} °C")
            col2.metric("💧 Humidity", f"{humidity}%")
            col3.metric("💨 Wind Speed", f"{wind} m/s")
            col4.metric("☁ Weather", weather)

            # ALERTS
            st.subheader("⚠ Weather Alerts")

            if temp > 35:
                st.error("🔥 High Temperature Alert")

            elif temp < 10:
                st.warning("🥶 Cold Weather Alert")

            else:
                st.success("✅ Weather Normal")

            # FORECAST API
            forecast_url = (
                f"{FORECAST_URL}"
                f"?latitude={lat}"
                f"&longitude={lon}"
                f"&daily=temperature_2m_max,temperature_2m_min"
                f"&timezone=auto"
            )

            forecast_response = requests.get(forecast_url)

            forecast_data = forecast_response.json()

            dates = forecast_data["daily"]["time"]
            max_temp = forecast_data["daily"]["temperature_2m_max"]
            min_temp = forecast_data["daily"]["temperature_2m_min"]

            df = pd.DataFrame({
                "Date": dates,
                "Max Temp": max_temp,
                "Min Temp": min_temp
            })

            st.subheader("📅 7-Day Forecast")

            st.dataframe(df)

            st.subheader("📈 Temperature Forecast")

            fig, ax = plt.subplots()

            ax.plot(dates, max_temp, marker='o', label='Max Temp')
            ax.plot(dates, min_temp, marker='o', label='Min Temp')

            ax.set_xlabel("Date")
            ax.set_ylabel("Temperature")

            ax.legend()

            plt.xticks(rotation=45)

            st.pyplot(fig)

            csv = df.to_csv(index=False)

            st.download_button(
                "⬇ Download CSV",
                csv,
                "forecast.csv",
                "text/csv"
            )

        else:
            st.error("❌ Invalid City Name or API Error")
            st.write(response.text)