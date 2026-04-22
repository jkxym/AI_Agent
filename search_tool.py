import requests
from bs4 import BeautifulSoup
from config import SEARCH_API_URL, BING_API_KEY

def search_internet(query, count=5):
    """Search the internet using Bing API and return results."""
    headers = {
        "Ocp-Apim-Subscription-Key": BING_API_KEY
    }
    params = {
        "q": query,
        "count": count,
        "responseFilter": "webpages"
    }
    
    try:
        response = requests.get(SEARCH_API_URL, headers=headers, params=params)
        response.raise_for_status()
        results = response.json()
        
        webpages = results.get('webPages', {}).get('value', [])
        search_results = []
        
        for page in webpages:
            search_results.append({
                "title": page.get('name'),
                "url": page.get('url'),
                "snippet": page.get('snippet')
            })
        
        return search_results
    except Exception as e:
        return [{"title": "Error", "url": "", "snippet": f"Search failed: {str(e)}"}]

def scrape_webpage(url):
    """Scrape content from a webpage."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style tags
        for script in soup(['script', 'style']):
            script.decompose()
        
        # Get text content
        text = soup.get_text(separator='\n', strip=True)
        
        # Limit text to 10000 characters to avoid token limits
        return text[:10000]
    except Exception as e:
        return f"Scraping failed: {str(e)}"
