"""
exporter.py - Simple export to CSV and JSON
Shows ALL data including images and links
"""

import csv
import json
import os
from datetime import datetime

def ensure_output_dir():
    """Create outputs folder if it doesn't exist"""
    if not os.path.exists('outputs'):
        os.makedirs('outputs')

def export_to_csv(data, filename=None):
    """Export data to CSV - Shows actual image URLs and links"""
    if not data:
        return False
    
    ensure_output_dir()
    
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"outputs/scraped_data_{timestamp}.csv"
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8-sig') as file:
            writer = csv.writer(file)
            
            # Headers
            writer.writerow([
                'URL',
                'Website Type',
                'Title',
                'Headings',
                'Paragraphs',
                'Images (URLs)',
                'Links (URLs)',
                'Total Headings',
                'Total Paragraphs',
                'Total Images',
                'Total Links'
            ])
            
            # Get website type
            from detector import detect_website_type
            website_type = detect_website_type(data['url'])
            
            # Join all lists with newlines for better readability
            headings_text = '\n'.join(data['headings']) if data['headings'] else 'No headings'
            paragraphs_text = '\n'.join(data['paragraphs']) if data['paragraphs'] else 'No paragraphs'
            images_text = '\n'.join(data['images']) if data['images'] else 'No images'
            links_text = '\n'.join(data['links']) if data['links'] else 'No links'
            
            # Write single row with all data
            writer.writerow([
                data['url'],
                website_type,
                data['title'],
                headings_text,
                paragraphs_text,
                images_text,
                links_text,
                data['statistics']['total_headings'],
                data['statistics']['total_paragraphs'],
                data['statistics']['total_images'],
                data['statistics']['total_links']
            ])
        
        print(f"✅ CSV saved: {filename}")
        return True
        
    except Exception as e:
        print(f"❌ CSV error: {str(e)}")
        return False

def export_to_json(data, filename=None):
    """Export to JSON - Shows everything"""
    if not data:
        return False
    
    ensure_output_dir()
    
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"outputs/scraped_data_{timestamp}.json"
    
    try:
        from detector import detect_website_type
        data['website_type'] = detect_website_type(data['url'])
        data['scraped_at'] = datetime.now().isoformat()
        
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        
        print(f"✅ JSON saved: {filename}")
        return True
        
    except Exception as e:
        print(f"❌ JSON error: {str(e)}")
        return False