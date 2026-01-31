import requests
import time
from config import TMDB_API_KEY, BASE_URL

HEADERS = {"User-Agent": "Mozilla/5.0"}

def safe_request(url, params, retries=3):
    for attempt in range(retries):
        try:
            r = requests.get(
                url,
                headers=HEADERS,
                params=params,
                timeout=10
            )
            r.raise_for_status()
            return r.json()
        except Exception as e:
            print(f"TMDB error (attempt {attempt+1}):", e)
            time.sleep(1)
    return None


def get_genres():
    url = f"{BASE_URL}/genre/movie/list"
    params = {
        "api_key": TMDB_API_KEY,
        "language": "en-US"
    }
    data = safe_request(url, params)
    return data.get("genres", []) if data else []


def discover_movies(genre_id=None, sort_by="popularity.desc", page=1):
    url = f"{BASE_URL}/discover/movie"
    params = {
        "api_key": TMDB_API_KEY,
        "language": "en-US",
        "sort_by": sort_by,
        "page": page,
        "include_adult": False
    }

    if genre_id:
        params["with_genres"] = genre_id

    data = safe_request(url, params)

    # fallback if TMDB fails
    if not data or not data.get("results"):
        params["sort_by"] = "popularity.desc"
        data = safe_request(url, params)

    return data.get("results", []) if data else []
