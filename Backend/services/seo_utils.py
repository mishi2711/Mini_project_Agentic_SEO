from bs4 import BeautifulSoup, Tag
from typing import Dict, List, Any
import re
from uuid import uuid4
import requests # Import the requests library

# --- NEW FUNCTION ---
def fetch_html_from_url(url: str) -> str:
    """Fetches the HTML content from a given URL."""
    try:
        # Add a common user-agent to pretend to be a browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        # Raise an exception for bad status codes (like 404 or 500)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        # Return a simple HTML string with the error
        return f"<html><body>Error fetching URL: {str(e)}</body></html>"
# --- END NEW FUNCTION ---


def _add_unique_ids(soup: BeautifulSoup) -> None:
    """Adds a unique data-id attribute to all relevant SEO tags for tracking."""
    target_tags = ['title', 'meta', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'img', 'video']
    
    for tag_name in target_tags:
        for tag in soup.find_all(tag_name):
            if not tag.has_attr('data-seo-id'):
                tag['data-seo-id'] = str(uuid4())

def parse_html_for_analysis(html_content: str) -> Dict[str, Any]:
    """
    Parses HTML to extract key SEO elements for initial analysis and assigns IDs.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Check if the fetched content was an error page
    if soup.body and "Error fetching URL" in soup.body.get_text():
        return {"error": "Failed to fetch and parse HTML from the URL."}

    _add_unique_ids(soup)
    
    analysis = {
        "title": soup.title.string if soup.title else None,
        "title_id": soup.title.get('data-seo-id') if soup.title else str(uuid4()),
        "h_tags": [],
        "alt_tags_missing": [],
        "initial_word_count": len(re.findall(r'\w+', soup.get_text())),
        "all_text": soup.get_text(separator=' ', strip=True),
        "initial_html_with_ids": str(soup)
    }

    meta_desc_tag = soup.find('meta', attrs={'name': 'description'})
    analysis["meta_description_content"] = meta_desc_tag.get('content', '') if meta_desc_tag else ""
    analysis["meta_description_id"] = meta_desc_tag.get('data-seo-id') if meta_desc_tag else str(uuid4())
    
    for i in range(1, 7):
        tag_name = f'h{i}'
        for element in soup.find_all(tag_name):
            analysis["h_tags"].append({
                "tag": tag_name,
                "text": element.get_text(strip=True),
                "id": element.get('data-seo-id')
            })
            
    for tag_name in ['img', 'video']:
        for element in soup.find_all(tag_name):
            alt_text = element.get('alt')
            if not alt_text:
                context = f"Source: {element.get('src') or element.get('poster') or 'N/A'}"
                analysis["alt_tags_missing"].append({
                    "tag": tag_name,
                    "src": context,
                    "id": element.get('data-seo-id'),
                    "current_alt": alt_text or ""
                })
                
    return analysis

def calculate_keyword_density(text: str, keyword: str) -> float:
    if not keyword:
        return 0.0
    text_lower = text.lower()
    keyword_lower = keyword.lower()
    word_count = len(re.findall(r'\w+', text_lower))
    keyword_count = len(re.findall(r'\b' + re.escape(keyword_lower) + r'\b', text_lower))
    if word_count == 0:
        return 0.0
    return (keyword_count / word_count) * 100

def apply_html_change(original_html: str, element_id: str, new_content: str, element_type: str) -> str:
    """
    Safely replaces the content of an HTML element based on its unique data-seo-id.
    """
    soup = BeautifulSoup(original_html, 'html.parser')
    target_tag = soup.find(attrs={'data-seo-id': element_id})

    if not target_tag:
        return original_html # Element not found

    if target_tag:
        if element_type in ['title', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p']:
            target_tag.string = new_content
        elif element_type == 'meta_description':
            target_tag['content'] = new_content
        elif element_type == 'alt':
            target_tag['alt'] = new_content
            
    return str(soup)