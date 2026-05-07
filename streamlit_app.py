import streamlit as st
import requests
import os
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import pandas as pd

# Load ENV
load_dotenv()

API_KEY = os.getenv("API_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# PAGE SETTINGS
st.set_page_config(
    page_title="AI Weather Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
}

h1, h2, h3 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🌦️ AI Weather Forecast Dashboard")

st.write("Real-Time Weather Intelligence System")

# SIDEBAR
st.sidebar.header("⚙️ Settings")

city = st.sidebar.text_input("Enter City Name", "Hyderabad")

# BUTTON
if st.sidebar.button("Get Weather"):

    if not API_KEY:
        st.error("API Key not found")

    else:

        # CURRENT WEATHER
        current_api = f"{CURRENT_URL}?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(current_api)

        if response.status_code == 200:

            data = response.json()

            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]
            pressure = data["main"]["pressure"]
            weather = data["weather"][0]["description"]

            # METRICS
            st.subheader(f"📍 Current Weather in {city}")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("🌡 Temperature", f"{temp} °C")
            c2.metric("💧 Humidity", f"{humidity}%")
            c3.metric("💨 Wind Speed", f"{wind} m/s")
            c4.metric("⚡ Pressure", f"{pressure} hPa")

            # AI SUMMARY
            st.subheader("🤖 AI Weather Summary")

            if temp > 35:
                st.error(
                    "🔥 Very hot weather detected. Stay hydrated and avoid afternoon travel."
                )

            elif "rain" in weather.lower():

                st.warning(
                    "🌧 Rain expected. Carry an umbrella and drive carefully."
                )

            elif wind > 10:

                st.warning(
                    "🌪 Strong wind detected. Outdoor activities are not recommended."
                )

            else:
                st.success(
                    "✅ Weather conditions look stable today."
                )

            # FORECAST API
            forecast_api = f"{FORECAST_URL}?q={city}&appid={API_KEY}&units=metric"

            forecast_response = requests.get(forecast_api)

            forecast_data = forecast_response.json()

            dates = []
            temps = []
            humidities = []

            for item in forecast_data["list"][:10]:

                dates.append(item["dt_txt"])
                temps.append(item["main"]["temp"])
                humidities.append(item["main"]["humidity"])

            # DATAFRAME
            df = pd.DataFrame({
                "Date": dates,
                "Temperature": temps,
                "Humidity": humidities
            })

            # TABLE
            st.subheader("📅 Forecast Data")

            st.dataframe(df)

            # CHARTS
            col1, col2 = st.columns(2)

            # TEMPERATURE CHART
            with col1:

                st.subheader("📈 Temperature Trend")

                fig, ax = plt.subplots(figsize=(6,3))

                ax.plot(dates, temps, marker='o')

                ax.set_xlabel("Date")
                ax.set_ylabel("Temp °C")

                plt.xticks(rotation=45)

                st.pyplot(fig)

            # HUMIDITY CHART
            with col2:

                st.subheader("💧 Humidity Trend")

                fig2, ax2 = plt.subplots(figsize=(6,3))

                ax2.bar(dates, humidities)

                ax2.set_xlabel("Date")
                ax2.set_ylabel("Humidity %")

                plt.xticks(rotation=45)

                st.pyplot(fig2)

            # CSV DOWNLOAD
            csv = df.to_csv(index=False)

            st.download_button(
                label="⬇ Download Forecast CSV",
                data=csv,
                file_name="forecast.csv",
                mime="text/csv"
            )

        else:
            st.error("❌ Invalid City or API Error")
            st.write(response.text)