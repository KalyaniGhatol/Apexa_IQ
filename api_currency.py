"""currency conversion service using ExchangeRate-API."""
from fastapi import FastAPI, HTTPException
import requests

class CurrencyConverter:

    def __init__(self):
        self.base_url = "https://v6.exchangerate-api.com/v6"
        self.api_key = "b978f7ccc0b013c9495435fd"

    def get_rates(self, base_currency):

        url = f"{self.base_url}/{self.api_key}/latest/{base_currency}"

        response = requests.get(url)

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=response.text)

        data = response.json()

        if data.get("result") != "success":
            raise HTTPException(status_code=400, detail=data)

        return data

    def convert_currency(self, from_currency, to_currency, amount):

        data = self.get_rates(from_currency)

        rates = data.get("conversion_rates")

        if to_currency not in rates:
            raise HTTPException(status_code=404, detail="Target currency not found")

        rate = rates[to_currency]

        converted_amount = amount * rate

        return {
            "from_currency": from_currency,
            "to_currency": to_currency,
            "amount": amount,
            "exchange_rate": rate,
            "converted_amount": converted_amount
        }

app = FastAPI()

currency_service = CurrencyConverter()

@app.get("/")
def home():
    return {"message": "Currency Conversion API running"}

@app.get("/convert")

def convert(
    from_currency: str,
    to_currency: str,
    amount: float
):

    result = currency_service.convert_currency(from_currency, to_currency, amount)

    return result