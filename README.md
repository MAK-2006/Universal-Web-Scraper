# 🌐 Universal Web Scraper Using Python

## 📌 Project Title
**Universal Web Scraper Using Python** (AI Lab Project)

---

## 🎯 Objective
The objective of this project is to build an automated web scraping tool with both **GUI** and **CLI** modes. It extracts structured data such as titles, headings, paragraphs, image URLs, and hyperlinks from public websites, classifies the site type, and exports results in **CSV** and **JSON** formats.

---

## 📦 Installation Steps

### 1. Clone or Download the Repository
```bash
cd Universal_Web_Scraper

2. Create a Virtual Environment

Windows:

python -m venv venv
venv\Scripts\activate

macOS / Linux:

python3 -m venv venv
source venv/bin/activate

3. Install Dependencies

pip install -r requirements.txt

📚 Required Libraries

Library

Purpose

beautifulsoup4

HTML parsing

requests

Fetch webpage content

pandas

Manage and export datasets

customtkinter

Build GUI

lxml

Fast HTML parser backend

fake-useragent

Generate random user-agents

pillow

Image handling in GUI

🚀 How to Run the Project

Method 1: Launcher (Recommended)

python run.py

Method 2: GUI Mode

python app_gui.py

Method 3: Terminal Mode

python app.py

📊 Expected Output

Example Terminal Output

==================================================
              SCRAPING RESULTS
==================================================
Target URL     : https://quotes.toscrape.com
Detected Type  : General Website
Page Title     : Quotes to Scrape

--- STATISTICS ---
Headings Count : 5
Paragraphs     : 10
Images Count   : 0
Links Count    : 15

Outputs saved to:
 - outputs/scraped_data_20260726.csv
 - outputs/scraped_data_20260726.json
==================================================

Example CSV Export

URL

Title

Website Type

Headings

Paragraphs

Images

Links

https://quotes.toscrape.com

Quotes to Scrape

General Website

Welcome

Top Quotes

/logo.png

/login

Example JSON Export

{
  "url": "https://quotes.toscrape.com",
  "title": "Quotes to Scrape",
  "website_type": "General Website",
  "headings": ["Welcome", "Top Quotes"],
  "paragraphs": ["Sample paragraph text..."],
  "images": ["https://quotes.toscrape.com/logo.png"],
  "links": ["https://quotes.toscrape.com/login"],
  "statistics": {
    "total_headings": 2,
    "total_paragraphs": 1,
    "total_images": 1,
    "total_links": 1
  },
  "scraped_at": "2026-07-26T10:30:00"
}