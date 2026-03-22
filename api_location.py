"""Geolocation lookup API using ip-api to fetch location details from an IP."""
from fastapi import FastAPI, HTTPException
import requests

class GeoLocationService:

    def __init__(self):
        self.base_url = "http://ip-api.com/json"

    def fetch_location(self, ip: str):

        url = f"{self.base_url}/{ip}"
        response = requests.get(url)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error fetching location")

        data = response.json()

        if data["status"] == "fail":
            raise HTTPException(status_code=404, detail="Invalid IP address")

        return data

    def format_location(self, data):

        return {
            "ip": data.get("query"),
            "country": data.get("country"),
            "region": data.get("regionName"),
            "city": data.get("city"),
            "zip": data.get("zip"),
            "latitude": data.get("lat"),
            "longitude": data.get("lon"),
            "timezone": data.get("timezone"),
            "isp": data.get("isp")
        }

app = FastAPI()

geo_service = GeoLocationService()

@app.get("/")
def home():
    return {"message": "Geolocation Lookup API running"}

@app.get("/location/{ip}")

def get_location(ip: str):

    data = geo_service.fetch_location(ip)

    return geo_service.format_location(data)