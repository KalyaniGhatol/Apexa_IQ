"""Public Holiday Calendar API using Nager.Date"""
from fastapi import FastAPI, HTTPException
import requests

class HolidayService:

    def __init__(self):
        self.base_url = "https://date.nager.at/api/v3/PublicHolidays"

    def fetch_holidays(self, year, country_code):

        url = f"{self.base_url}/{year}/{country_code}"

        response = requests.get(url)

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=response.text)

        return response.json()

    def format_holidays(self, data):

        holidays = []

        for holiday in data:

            holidays.append({
                "name": holiday.get("name"),
                "local_name": holiday.get("localName"),
                "date": holiday.get("date"),
                "country_code": holiday.get("countryCode"),
                "global": holiday.get("global")
            })

        return {
            "total_holidays": len(holidays),
            "holidays": holidays
        }

app = FastAPI()

holiday_service = HolidayService()

@app.get("/")
def home():
    return {"message": "Public Holiday Calendar API running"}

@app.get("/holidays")

def get_holidays(
    year: int,
    country_code: str
):

    data = holiday_service.fetch_holidays(year, country_code)

    result = holiday_service.format_holidays(data)

    return result