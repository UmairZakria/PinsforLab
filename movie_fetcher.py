import requests
import time

class MovieFetcher:
    def __init__(self, api_url="https://movies.umairlab.com/api/search"):
        self.api_url = api_url
        self.headers = {"Content-Type": "application/json"}

    def fetch_movies(self, query, quantity=24, offset=0, type="movie", years=None, has_image=False, issearch=True, isdiscover=False):
        payload = {
            "query": query,
            "type": type,
            "quantity": quantity,
            "offset": offset,
            "has_image": has_image,
            "issearch": issearch,
            "isdiscover": isdiscover
        }
        if years:
            payload["years"] = years
        try:
            response = requests.post(self.api_url, json=payload, headers=self.headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error fetching movies: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"Exception during fetch: {e}")
            return None

    def get_unique_movies(self, queries, target_count, duplicate_checker, years=None, has_image=False, issearch=True, isdiscover=False):
        collected_movies = []
        offset = 0
        query_index = 0
        
        while len(collected_movies) < target_count and query_index < len(queries):
            query = queries[query_index]
            print(f"Fetching movies for query: '{query}' at offset: {offset} (Mode: {'Discover' if isdiscover else 'Search'})")
            
            data = self.fetch_movies(query, quantity=50, offset=offset, years=years, has_image=has_image, issearch=issearch, isdiscover=isdiscover)
            if not data or not data.get('results'):
                print(f"No more results for query: '{query}'")
                query_index += 1
                offset = 0
                continue
            
            for movie in data['results']:
                title = movie.get('item_title')
                if not duplicate_checker.is_duplicate(title) and not any(m['item_title'] == title for m in collected_movies):
                    collected_movies.append(movie)
                    if len(collected_movies) >= target_count:
                        break
            
            offset += 50
            if offset >= 500: # Safety cap per query
                query_index += 1
                offset = 0
                
            time.sleep(1) # Be nice to the API
            
        return collected_movies[:target_count]
