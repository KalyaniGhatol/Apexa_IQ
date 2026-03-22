'''crypto price tracker using CoinGecko API.'''
from fastapi import FastAPI, HTTPException
import requests

class CryptoService:
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"

    def get_price(self, coin_id, currency):

        url = f"{self.base_url}/simple/price"

        params = {
            "ids": coin_id,
            "vs_currencies": currency
        }

        response = requests.get(url, params=params)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error fetching crypto price")

        return response.json()

    def get_market_data(self, currency):

        url = f"{self.base_url}/coins/markets"

        params = {
            "vs_currency": currency,
            "order": "market_cap_desc",
            "per_page": 10,
            "page": 1
        }

        response = requests.get(url, params=params)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error fetching market data")

        return response.json()

    def format_market_data(self, data):

        coins = []

        for coin in data:
            coins.append({
                "name": coin["name"],
                "symbol": coin["symbol"],
                "price": coin["current_price"],
                "market_cap": coin["market_cap"],
                "volume": coin["total_volume"]
            })

        return {
            "total_coins": len(coins),
            "coins": coins
        }

app = FastAPI()

crypto_service = CryptoService()


@app.get("/")
def home():
    return {"message": "Crypto Price Tracker API running"}

@app.get("/price")

def get_crypto_price(
    coin: str,
    currency: str = "usd"
):

    data = crypto_service.get_price(coin, currency)

    return {
        "coin": coin,
        "currency": currency,
        "price": data.get(coin, {}).get(currency)
    }


@app.get("/market")

def get_market(currency: str = "usd"):

    data = crypto_service.get_market_data(currency)

    return crypto_service.format_market_data(data)