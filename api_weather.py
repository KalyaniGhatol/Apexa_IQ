"""Fetching weather data using OpenWeatherMap API with caching"""
from fastapi import FastAPI, params
import requests
from cachetools import TTLCache


class WeatherService:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.cache = TTLCache(maxsize=100, ttl=600)

    def get_weather(self, city):

        if city in self.cache:
            return {"source": "cache", "data": self.cache[city]}

        params = {
        "q": city,
        "appid": self.api_key,
        "units": "metric"
        }

        response = requests.get(self.base_url, params=params)
        data = response.json()
        
        if response.status_code != 200:
            return {
                "error": "Unable to fetch weather",
                "details": data
        }

        result = {
            "city": city,
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"]
        }

        self.cache[city] = result

        return {"source": "api", "data": result}

app = FastAPI()

weather_service = WeatherService("f640a2fae45c262de4a80ff181376d41")
@app.get("/")
def root():
    return {"message": "Welcome to the Weather API! Use /weather?city=CityName to get weather data."}

@app.get("/weather")
def weather(city: str):
    return weather_service.get_weather(city)