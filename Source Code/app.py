"""
app.py - Main program for Universal Web Scraper
Simple menu-driven interface
"""

from utils import is_valid_url
from scraper import scrape_website, display_stats
from exporter import export_to_csv, export_to_json
from detector import detect_website_type
import os
import time

def clear_screen():
    """
    Clear the terminal screen
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """
    Print project header
    """
    print("=" * 60)
    print("         🌐 UNIVERSAL WEB SCRAPER")
    print("=" * 60)
    print("   Extract data from any website automatically")
    print("=" * 60)

def main_menu():
    """
    Display main menu and get user choice
    """
    print("\n📋 MAIN MENU")
    print("-" * 40)
    print("  [1] Scrape a new website")
    print("  [2] Show previous scraped data")
    print("  [3] About this project")
    print("  [0] Exit")
    print("-" * 40)
    
    choice = input("\nEnter your choice: ").strip()
    return choice

def scrape_website_flow():
    """
    Complete scraping workflow
    """
    clear_screen()
    print_header()
    
    print("\n🌐 Enter website URL")
    print("   (e.g., https://quotes.toscrape.com)")
    print("   (e.g., https://books.toscrape.com)")
    print("   (e.g., https://example.com)")
    
    url = input("\nURL: ").strip()
    
    # Validate URL
    if not is_valid_url(url):
        print("\n❌ Invalid URL! Please include http:// or https://")
        input("\nPress Enter to continue...")
        return
    
    # Detect website type
    website_type = detect_website_type(url)
    print(f"\n🏷️  Website Type: {website_type}")
    
    # Confirm before scraping
    print(f"\n📌 Scraping: {url}")
    confirm = input("Continue? (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("❌ Cancelled")
        input("\nPress Enter to continue...")
        return
    
    # Start scraping
    print("\n⏳ Scraping in progress...")
    print("-" * 40)
    
    data = scrape_website(url)
    
    if not data:
        print("\n❌ Scraping failed!")
        print("   Possible reasons:")
        print("   • Website is down")
        print("   • URL is incorrect")
        print("   • Website blocked the request")
        print("   • Network connection issue")
        input("\nPress Enter to continue...")
        return
    
    # Display statistics
    display_stats(data)
    
    # Show website type
    print(f"\n🏷️  Website Type: {website_type}")
    
    # Show first few items
    print(f"\n📄 Title: {data['title']}")
    print(f"📑 Headings ({len(data['headings'])} found):")
    for i, heading in enumerate(data['headings'][:3], 1):
        print(f"   {i}. {heading[:80]}...")
    if len(data['headings']) > 3:
        print(f"   ... and {len(data['headings']) - 3} more")
    
    # Export options
    print("\n💾 Export Options:")
    print("  [1] Export to CSV only")
    print("  [2] Export to JSON only")
    print("  [3] Export to both")
    print("  [0] Skip export")
    
    export_choice = input("\nSelect export option: ").strip()
    
    success_count = 0
    
    if export_choice in ['1', '3']:
        if export_to_csv(data):
            success_count += 1
    
    if export_choice in ['2', '3']:
        if export_to_json(data):
            success_count += 1
    
    if export_choice == '0':
        print("⏭️ Export skipped")
    elif success_count > 0:
        print(f"\n✅ Data exported successfully! ({success_count} file(s))")
        print("   📁 Check the 'outputs' folder")
    
    # Show sample data
    if data['paragraphs']:
        print("\n📝 Sample Paragraph:")
        print(f"   {data['paragraphs'][0][:150]}...")
    
    if data['images']:
        print(f"\n🖼️  Found {len(data['images'])} images")
    
    if data['links']:
        print(f"🔗 Found {len(data['links'])} links")
    
    input("\nPress Enter to continue...")

def show_scraped_data():
    """
    Show previously scraped data
    """
    clear_screen()
    print_header()
    
    print("\n📁 Previously Scraped Data")
    print("-" * 40)
    
    # Check outputs folder
    if not os.path.exists('outputs'):
        print("📂 No data found. Please scrape a website first!")
        input("\nPress Enter to continue...")
        return
    
    files = os.listdir('outputs')
    csv_files = [f for f in files if f.endswith('.csv')]
    json_files = [f for f in files if f.endswith('.json')]
    
    if not csv_files and not json_files:
        print("📂 No data found. Please scrape a website first!")
        input("\nPress Enter to continue...")
        return
    
    print("\n📄 CSV Files:")
    if csv_files:
        for file in csv_files:
            size = os.path.getsize(f"outputs/{file}")
            print(f"   • {file} ({size} bytes)")
    else:
        print("   No CSV files found")
    
    print("\n📄 JSON Files:")
    if json_files:
        for file in json_files:
            size = os.path.getsize(f"outputs/{file}")
            print(f"   • {file} ({size} bytes)")
    else:
        print("   No JSON files found")
    
    print(f"\n📁 Location: {os.path.abspath('outputs')}")
    
    input("\nPress Enter to continue...")

def about_project():
    """
    Display project information
    """
    clear_screen()
    print_header()
    
    print("\n📖 ABOUT THIS PROJECT")
    print("-" * 40)
    print("\n📌 Project: Universal Web Scraper")
    print("👤 Created for: AI Lab Project")
    print("\n🎯 Objective:")
    print("   Automatically extract information from websites")
    print("\n⚙️ Features:")
    print("   • Extract: Title, Headings, Paragraphs, Images, Links")
    print("   • Detect: Website type (News, Job, E-commerce, etc.)")
    print("   • Export: CSV and JSON formats")
    print("\n🛠️ Technologies Used:")
    print("   • Python 3.12")
    print("   • BeautifulSoup4 - HTML parsing")
    print("   • Requests - Download webpages")
    print("   • Pandas - Data handling")
    print("   • Fake-UserAgent - Avoid blocking")
    print("\n📁 Output Location:")
    print("   Data saved in 'outputs' folder")
    
    input("\nPress Enter to continue...")

def main():
    """
    Main program loop
    """
    while True:
        clear_screen()
        print_header()
        choice = main_menu()
        
        if choice == '1':
            scrape_website_flow()
        elif choice == '2':
            show_scraped_data()
        elif choice == '3':
            about_project()
        elif choice == '0':
            print("\n👋 Thank you for using Universal Web Scraper!")
            print("   Goodbye!")
            time.sleep(1)
            break
        else:
            print("\n❌ Invalid choice! Please select 0-3")
            time.sleep(1.5)

if __name__ == "__main__":
    main()