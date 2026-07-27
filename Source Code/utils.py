"""
utils.py - Helper functions for the web scraper
Handles common problems like:
- Network errors
- Timeout issues
- User-agent rotation
- Invalid URLs
"""

import requests
from fake_useragent import UserAgent
import time
import re
from urllib.parse import urlparse

def get_headers():
    """
    Get random browser headers to avoid blocking
    This solves the "website blocking scraper" problem
    """
    ua = UserAgent()
    return {
        'User-Agent': ua.random,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }

def fetch_page(url, max_retries=3):
    """
    Fetch a webpage with retry logic
    Solves: timeout and connection errors
    
    Returns: HTML content or None if fails
    """
    headers = get_headers()
    
    for attempt in range(max_retries):
        try:
            print(f"  Attempt {attempt + 1}/{max_retries}...")
            
            # Timeout after 10 seconds to avoid hanging
            response = requests.get(url, headers=headers, timeout=10)
            
            # Check if request was successful
            if response.status_code == 200:
                return response.text
            else:
                print(f"  Status code: {response.status_code}")
                
        except requests.exceptions.Timeout:
            print(f"  ⚠️ Timeout error - trying again...")
            time.sleep(2)  # Wait before retry
            
        except requests.exceptions.ConnectionError:
            print(f"  ⚠️ Connection error - trying again...")
            time.sleep(2)
            
        except Exception as e:
            print(f"  ⚠️ Error: {str(e)}")
            time.sleep(2)
    
    print(f"❌ Failed to fetch page after {max_retries} attempts")
    return None

def is_valid_url(url):
    """
    Check if URL is valid
    Solves: invalid URL crashes
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def clean_text(text):
    """
    Clean extracted text by removing extra spaces and newlines
    """
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text)  # Replace multiple spaces with single
    text = text.strip()  # Remove leading/trailing spaces
    return text

def safe_extract(element, attribute=None):
    """
    Safely extract text from BeautifulSoup element
    Prevents AttributeError if element is None
    """
    if element is None:
        return "Not found"
    
    if attribute:
        value = element.get(attribute)
        return clean_text(value) if value else "Not found"
    else:
        return clean_text(element.text) if element.text else "Not found"