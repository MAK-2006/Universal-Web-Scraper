"""
detector.py - Detects website type based on URL and page content
"""

import requests
from bs4 import BeautifulSoup

def detect_website_type(url):
    url_lower = url.lower()

    # Keyword lists
    news_keywords = ['news', 'bbc', 'cnn', 'nytimes', 'guardian', 'reuters']
    job_keywords = ['indeed', 'linkedin', 'naukri', 'glassdoor', 'monster', 'jobs']
    ecommerce_keywords = ['amazon', 'flipkart', 'ebay', 'shop', 'store', 'walmart']
    blog_keywords = ['blog', 'wordpress', 'medium', 'substack', 'blogger']
    edu_keywords = ['.edu', 'school', 'university', 'college', 'course']

    # First check URL
    for keyword in news_keywords:
        if keyword in url_lower:
            return "News Website"
    for keyword in job_keywords:
        if keyword in url_lower:
            return "Job Website"
    for keyword in ecommerce_keywords:
        if keyword in url_lower:
            return "E-commerce Website"
    for keyword in blog_keywords:
        if keyword in url_lower:
            return "Blog"
    for keyword in edu_keywords:
        if keyword in url_lower:
            return "Educational Website"

    # If URL doesn’t match, check page content
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "lxml")

        text = soup.get_text().lower()

        if any(word in text for word in news_keywords):
            return "News Website"
        if any(word in text for word in job_keywords):
            return "Job Website"
        if any(word in text for word in ecommerce_keywords):
            return "E-commerce Website"
        if any(word in text for word in blog_keywords):
            return "Blog"
        if any(word in text for word in edu_keywords):
            return "Educational Website"

    except Exception:
        pass

    return "General Website"