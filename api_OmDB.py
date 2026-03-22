"""Movie search API using OMDb API"""
from fastapi import FastAPI, HTTPException
import requests

class MovieSearchService:
    
    def __init__(self):
        self.base_url = "http://www.omdbapi.com/"
        self.api_key = "c9c43019"

    def fetch_movies(self, title, page=1, year=None, movie_type=None):

        params = {
            "apikey": self.api_key,
            "s": title,
            "page": page
        }

        if year:
            params["y"] = year

        if movie_type:
            params["type"] = movie_type

        response = requests.get(self.base_url, params=params)

        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error connecting to OMDb API")

        data = response.json()

        if data.get("Response") == "False":
            raise HTTPException(status_code=404, detail=data.get("Error"))

        return data

    def format_movies(self, data):

        movies = []

        for movie in data.get("Search", []):
            movies.append({
                "title": movie.get("Title"),
                "year": movie.get("Year"),
                "type": movie.get("Type"),
                "imdb_id": movie.get("imdbID"),
                "poster": movie.get("Poster")
            })

        return {
            "total_results": data.get("totalResults"),
            "movies": movies
        }


app = FastAPI()

movie_service = MovieSearchService()

@app.get("/search")

def search_movies(
        title: str,
        page: int = 1,
        year: int = None,
        movie_type: str = None
):

    data = movie_service.fetch_movies(
        title=title,
        page=page,
        year=year,
        movie_type=movie_type
    )

    result = movie_service.format_movies(data)

    return result