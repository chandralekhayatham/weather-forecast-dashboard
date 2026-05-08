import streamlit as st
import requests

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Weather Forecast App",
    page_icon="🌦",
    layout="centered"
)

# -----------------------------
# API KEY
# -----------------------------
API_KEY = "YOUR_API_KEY"

# -----------------------------
# TITLE
# -----------------------------
st.title("🌦 Weather Forecast Dashboard")

st.markdown("### Real-Time Weather Monitoring System")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("Weather App")

city = st.sidebar.text_input("Enter City Name")

# -----------------------------
# BUTTON
# -----------------------------
if st.sidebar.button("Get Weather"):

    if city == "":
        st.warning("Please enter city name")

    else:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:
            st.error("City not found")

        else:

            # DATA
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            condition = data["weather"][0]["description"]
            wind = data["wind"]["speed"]

            # SUCCESS MESSAGE
            st.success(f"Live Weather Data for {city}")

            # METRICS
            col1, col2 = st.columns(2)

            with col1:
                st.metric("🌡 Temperature", f"{temp} °C")
                st.metric("💧 Humidity", f"{humidity}%")

            with col2:
                st.metric("🌬 Wind Speed", f"{wind} m/s")
                st.metric("📊 Pressure", f"{pressure} hPa")

            # CONDITION
            st.subheader("☁ Weather Condition")
            st.info(condition.title())

            # ALERTS
            st.subheader("⚠ Weather Alerts")

            alert = False

            if temp > 35:
                st.warning("High Temperature Alert!")
                alert = True

            if humidity > 80:
                st.warning("High Humidity Alert!")
                alert = True

            if "rain" in condition:
                st.warning("Rain Alert!")
                alert = True

            if not alert:
                st.success("No weather alerts")

# FOOTER
st.markdown("---")
st.caption("Built using Python, Streamlit & OpenWeather API")