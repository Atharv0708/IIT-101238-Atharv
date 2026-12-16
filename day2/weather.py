import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

def get_current_weather(city_name):

    api_key = os.getenv("OPENWEATHER_API_KEY")

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    complete_url = f"{base_url}?q={city_name}&appid={api_key}&units=metric"

    try:
        response = requests.get(complete_url)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Error fetching weather:", e)

    except json.JSONDecodeError:
        print("Error decoding JSON response.")

    return None