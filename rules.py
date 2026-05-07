def generate_alerts(temp, humidity, wind_speed, weather):

    alerts = []

    if temp >= 35:
        alerts.append("High Temperature Alert")

    if humidity >= 80:
        alerts.append("High Humidity Alert")

    if wind_speed >= 10:
        alerts.append("High Wind Alert")

    if weather.lower() in ["rain", "drizzle", "thunderstorm"]:
        alerts.append("Rain Alert")

    return alerts