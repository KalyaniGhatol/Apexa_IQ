"""News Aggregation API using NewsData.io"""
from fastapi import FastAPI, HTTPException
import requests

class NewsAggregator:

    def __init__(self):
        self.base_url = "https://newsdata.io/api/1/latest"
        self.api_key = "pub_7abf8c94d6c84d9b9ed989a1209a8174"

    def fetch_news(self, keyword=None, country_code=None, category=None, page_token=None):

        params = {
            "apikey": self.api_key
        }

        if keyword:
            params["q"] = keyword

        if country_code:
            params["country"] = country_code

        if category:
            params["category"] = category

        # Page token (NewsData uses token pagination)
        if page_token:
            params["page"] = page_token

        response = requests.get(self.base_url, params=params)

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=response.text)

        data = response.json()

        if data.get("status") != "success":
            raise HTTPException(status_code=400, detail=data)

        return data

    def format_news(self, data):

        articles = []

        for article in data.get("results", []):

            articles.append({
                "title": article.get("title"),
                "description": article.get("description"),
                "source": article.get("source_id"),
                "url": article.get("link"),
                "published_date": article.get("pubDate"),
                "country": article.get("country"),
                "category": article.get("category")
            })

        return {
            "total_results": data.get("totalResults"),
            "next_page": data.get("nextPage"),
            "articles": articles
        }

app = FastAPI()

news_service = NewsAggregator()

@app.get("/")
def home():
    return {"message": "News Aggregation API is running"}

@app.get("/news")
def get_news(
    keyword: str = None,
    country_code: str = None,
    category: str = None,
    page_token: str = None
):

    data = news_service.fetch_news(keyword, country_code, category, page_token)

    result = news_service.format_news(data)

    return result