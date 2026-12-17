import streamlit as st
import os
from dotenv import load_dotenv
import requests

load_dotenv()
st.title("My Weather Application")
city = st.text_input("City")
if st.button("Get Weather"):
    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }
    try:
        resp = requests.get(WEATHER_URL, weather_params)
        resp.raise_for_status()
        result = resp.json()
        st.json(result)
    except Exception as err:
        st.write("ERROR: " + str(err))
        st.toast("ERROR: " + str(err))