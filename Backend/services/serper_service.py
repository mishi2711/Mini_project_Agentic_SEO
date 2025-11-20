import os
import requests

class SerperService:
    def __init__(self):
        self.api_key = os.getenv("SERPER_API_KEY")
        self.base_url = "https://google.serper.dev/"

    def fetch_serp_results(self, keyword: str, num_results: int = 5) -> list:
        """Fetches organic search results for a given keyword."""
        if not self.api_key:
            raise ValueError("SERPER_API_KEY not set in environment.")

        url = f"{self.base_url}search"
        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        payload = {
            "q": keyword,
            "num": num_results,
            "gl": "us", # Target country for results
            "hl": "en"  # Target language
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status() # Raises an HTTPError for bad responses (4xx or 5xx)
            data = response.json()
            
            # Filter and return key data for the top organic results
            organic_results = data.get("organic", [])
            
            # We only need the title, snippet, and link for competitor analysis
            return [{
                "title": res.get("title"),
                "snippet": res.get("snippet"),
                "link": res.get("link")
            } for res in organic_results]

        except requests.RequestException as e:
            print(f"Serper API Error: {e}")
            return []