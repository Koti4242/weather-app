import requests
import streamlit as st

API_KEY = "bf5d0ab4106e4c1e714041445d34abc2"

st.title("🌦 Weather App")

city = st.text_input("Enter City Name")

if city:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] == 200:
        st.write("Temperature:", data["main"]["temp"], "°C")
        st.write("Humidity:", data["main"]["humidity"], "%")
        st.write("Weather:", data["weather"][0]["description"])
    else:
        st.write("City not found")