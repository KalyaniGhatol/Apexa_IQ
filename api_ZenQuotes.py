"""Quote-of-the-day API integrating ZenQuotes API with caching."""
from fastapi import FastAPI, HTTPException
import requests
from datetime import datetime

class QuoteService:

    def __init__(self):
        self.base_url = "https://zenquotes.io/api"
        self.cached_quote = None
        self.last_updated = None

    def fetch_quote(self):
        url = f"{self.base_url}/random"
        response = requests.get(url)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error fetching quote")

        return response.json()[0]

    def get_quote(self):

        today = datetime.now().date()

        if self.cached_quote and self.last_updated == today:
            return {
                "source": "cache",
                "quote": self.cached_quote
            }

        quote = self.fetch_quote()

        self.cached_quote = quote
        self.last_updated = today

        return {
            "source": "api",
            "quote": quote
        }

app = FastAPI()

quote_service = QuoteService()
@app.get("/quote")
def quote_of_the_day():
    return quote_service.get_quote()