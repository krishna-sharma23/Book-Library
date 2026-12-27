import requests
from .base import BookResult

class OpenLibrary:
    def search(self, query):
        url = "https://openlibrary.org/search.json"
        params = {
            "q": query,
            "fields": "key,title,author_name,cover_i,subject",
            "limit": 10,
        }
        headers = {"User-Agent": "members/1.0 (drknightmare232007@example.com)"}

        try:
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            docs = response.json().get("docs", [])
            # print(docs[0])
            results = []
            # docs = data[2]
            for doc in docs:
                cover_i = doc.get("cover_i")
                results.append(BookResult(
                    authors=doc.get("author_name", []),
                    title=doc.get("title", "Untitled"),
                    link="https://openlibrary.org" + doc["key"],
                    cover=f"https://covers.openlibrary.org/b/id/{cover_i}-M.jpg" if cover_i else None,
                    genre=[s for s in doc.get("subject", []) if ":" not in s][:3],
                    external_id=doc["key"].split("/")[-1],
                ))
            return results
        except (requests.RequestException, ValueError):
            return []
