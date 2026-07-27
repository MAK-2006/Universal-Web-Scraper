"""
scraper.py - Core scraping functionality
Extracts: Title, Headings, Paragraphs, Images, Links
"""

from bs4 import BeautifulSoup
from utils import fetch_page, clean_text, safe_extract
import time

def scrape_website(url):
    print(f"\n🔍 Scraping: {url}")
    
    # 1. Fetch page
    html_content = fetch_page(url)
    if not html_content:
        return None
    
    # 2. Parse HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    print("📝 Extracting data...")
    
    # Title
    title = safe_extract(soup.title) if soup.title else "No title found"
    
    # Headings
    headings = []
    for h_tag in ['h1', 'h2', 'h3']:
        for elem in soup.find_all(h_tag):
            text = clean_text(elem.text)
            if text and len(text) > 3:
                headings.append(text)
    if not headings:
        for elem in soup.find_all(['h4', 'h5', 'h6', 'strong', 'b'])[:10]:
            text = clean_text(elem.text)
            if text and len(text) > 5:
                headings.append(text)
    
    # Paragraphs
    paragraphs = []
    for p in soup.find_all('p'):
        text = clean_text(p.text)
        if text and len(text) > 20:
            paragraphs.append(text)
    
    # ✅ Images
    images = []
    for img in soup.find_all('img'):
        src = img.get('src')
        if src:
            if src.startswith('http'):
                images.append(src)
            elif src.startswith('/'):
                images.append(url.rstrip('/') + src)
            else:
                images.append(url.rstrip('/') + '/' + src.lstrip('/'))
        # srcset support
        srcset = img.get('srcset')
        if srcset:
            first_url = srcset.split(',')[0].strip().split(' ')[0]
            if first_url and first_url not in images:
                images.append(first_url)
    # Remove duplicates
    images = list(dict.fromkeys(images))
    
    # ✅ Links
    links = []
    for a in soup.find_all('a', href=True):
        href = a['href']
        if href.startswith('http'):
            links.append(href)
        elif href.startswith('/'):
            links.append(url.rstrip('/') + href)
        else:
            links.append(url.rstrip('/') + '/' + href.lstrip('/'))
    links = list(dict.fromkeys(links))
    
    # 4. Return structured data
    data = {
        'url': url,
        'title': title,
        'headings': headings[:20],
        'paragraphs': paragraphs[:30],
        'images': images[:20],
        'links': links[:50],
        'statistics': {
            'total_headings': len(headings),
            'total_paragraphs': len(paragraphs),
            'total_images': len(images),
            'total_links': len(links)
        }
    }
    return data

def display_stats(data):
    if not data:
        return
    stats = data.get('statistics', {})
    print("\n📊 Scraping Statistics:")
    print(f"  • Headings found: {stats.get('total_headings', 0)}")
    print(f"  • Paragraphs found: {stats.get('total_paragraphs', 0)}")
    print(f"  • Images found: {stats.get('total_images', 0)}")
    print(f"  • Links found: {stats.get('total_links', 0)}")
