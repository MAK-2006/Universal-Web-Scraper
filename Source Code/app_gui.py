"""
app_gui.py - Web Scraper with Modern GUI
Using CustomTkinter for a clean, attractive interface
"""

import customtkinter as ctk
from tkinter import messagebox, scrolledtext
import threading
import os
from datetime import datetime
import webbrowser

# Import your scraper modules
from utils import is_valid_url
from scraper import scrape_website, display_stats
from exporter import export_to_csv, export_to_json
from detector import detect_website_type

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: "dark", "light", "system"
ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

class WebScraperGUI:
    def __init__(self):
        # Create main window
        self.window = ctk.CTk()
        self.window.title("Universal Web Scraper")
        self.window.geometry("900x700")
        
        # Center the window
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')
        
        # Make window resizable
        self.window.grid_columnconfigure(0, weight=1)
        self.window.grid_rowconfigure(0, weight=1)
        
        # Create main container
        self.main_container = ctk.CTkFrame(self.window)
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Store scraped data
        self.scraped_data = None
        
        # Build GUI
        self.build_header()
        self.build_input_section()
        self.build_results_section()
        self.build_status_bar()
        
    def build_header(self):
        """Create header section"""
        header_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame,
            text="🌐 Universal Web Scraper",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack()
        
        # Subtitle
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Extract data from any website automatically",
            font=ctk.CTkFont(size=14)
        )
        subtitle_label.pack()
        
        # Separator
        separator = ctk.CTkFrame(header_frame, height=2, fg_color="gray")
        separator.pack(fill="x", pady=10)
        
    def build_input_section(self):
        """Create input section"""
        input_frame = ctk.CTkFrame(self.main_container)
        input_frame.pack(fill="x", pady=(0, 20))
        
        # URL Input
        url_label = ctk.CTkLabel(
            input_frame,
            text="📌 Enter Website URL:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        url_label.pack(anchor="w", padx=10, pady=(10, 0))
        
        # URL Entry with button
        url_entry_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        url_entry_frame.pack(fill="x", padx=10, pady=5)
        
        self.url_entry = ctk.CTkEntry(
            url_entry_frame,
            placeholder_text="https://quotes.toscrape.com",
            height=45,
            font=ctk.CTkFont(size=14)
        )
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        self.scrape_button = ctk.CTkButton(
            url_entry_frame,
            text="🚀 Scrape",
            height=45,
            width=120,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.start_scraping
        )
        self.scrape_button.pack(side="right")
        
        # Example URLs
        examples_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        examples_frame.pack(fill="x", padx=10, pady=5)
        
        example_label = ctk.CTkLabel(
            examples_frame,
            text="Quick test: ",
            font=ctk.CTkFont(size=12)
        )
        example_label.pack(side="left")
        
        examples = [
            ("Quotes", "https://quotes.toscrape.com"),
            ("Books", "https://books.toscrape.com"),
            ("Example", "https://example.com")
        ]
        
        for name, url in examples:
            btn = ctk.CTkButton(
                examples_frame,
                text=name,
                width=60,
                height=25,
                font=ctk.CTkFont(size=11),
                command=lambda u=url: self.set_example_url(u)
            )
            btn.pack(side="left", padx=5)
            
        # Export options frame
        export_frame = ctk.CTkFrame(input_frame, fg_color="transparent")
        export_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        export_label = ctk.CTkLabel(
            export_frame,
            text="Export to:",
            font=ctk.CTkFont(size=13)
        )
        export_label.pack(side="left", padx=(0, 10))
        
        self.export_csv_var = ctk.BooleanVar(value=True)
        self.export_json_var = ctk.BooleanVar(value=True)
        
        csv_check = ctk.CTkCheckBox(
            export_frame,
            text="CSV",
            variable=self.export_csv_var,
            font=ctk.CTkFont(size=13)
        )
        csv_check.pack(side="left", padx=5)
        
        json_check = ctk.CTkCheckBox(
            export_frame,
            text="JSON",
            variable=self.export_json_var,
            font=ctk.CTkFont(size=13)
        )
        json_check.pack(side="left", padx=5)
        
    def build_results_section(self):
        """Create results section"""
        results_frame = ctk.CTkFrame(self.main_container)
        results_frame.pack(fill="both", expand=True)
        
        # Results header
        results_header = ctk.CTkFrame(results_frame, fg_color="transparent")
        results_header.pack(fill="x", padx=10, pady=5)
        
        self.status_label = ctk.CTkLabel(
            results_header,
            text="📊 Results will appear here",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.status_label.pack(side="left")
        
        # Clear button
        self.clear_button = ctk.CTkButton(
            results_header,
            text="Clear",
            width=60,
            height=25,
            font=ctk.CTkFont(size=11),
            command=self.clear_results
        )
        self.clear_button.pack(side="right")
        
        # Results text area
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            wrap="word",
            font=("Consolas", 11),
            bg="#1a1a2e",
            fg="#ffffff",
            insertbackground="white",
            relief="flat",
            borderwidth=0
        )
        self.results_text.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Configure tags for colored text
        self.results_text.tag_config("title", foreground="#4fc3f7", font=("Consolas", 13, "bold"))
        self.results_text.tag_config("success", foreground="#81c784")
        self.results_text.tag_config("error", foreground="#ef5350")
        self.results_text.tag_config("info", foreground="#ffb74d")
        self.results_text.tag_config("heading", foreground="#ffd54f")
        self.results_text.tag_config("link", foreground="#4fc3f7", underline=True)
        
    def build_status_bar(self):
        """Create status bar"""
        status_frame = ctk.CTkFrame(self.main_container, height=30)
        status_frame.pack(fill="x", pady=(10, 0))
        
        self.status_bar = ctk.CTkLabel(
            status_frame,
            text="✅ Ready",
            font=ctk.CTkFont(size=12)
        )
        self.status_bar.pack(side="left", padx=10)
        
        # Theme toggle
        theme_frame = ctk.CTkFrame(status_frame, fg_color="transparent")
        theme_frame.pack(side="right", padx=10)
        
        theme_switch = ctk.CTkSwitch(
            theme_frame,
            text="Light Mode",
            command=self.toggle_theme,
            progress_color="#4fc3f7"
        )
        theme_switch.pack(side="left")
        
    def set_example_url(self, url):
        """Set example URL in entry field"""
        self.url_entry.delete(0, "end")
        self.url_entry.insert(0, url)
        
    def toggle_theme(self):
        """Toggle between dark and light mode"""
        current = ctk.get_appearance_mode()
        if current == "Dark":
            ctk.set_appearance_mode("Light")
        else:
            ctk.set_appearance_mode("Dark")
            
    def update_status(self, message, status_type="info"):
        """Update status bar"""
        self.status_bar.configure(text=message)
        
    def clear_results(self):
        """Clear results text area"""
        self.results_text.delete(1.0, "end")
        self.status_label.configure(text="📊 Ready")
        self.update_status("✅ Cleared")
        
    def start_scraping(self):
        """Start scraping in a separate thread"""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Warning", "Please enter a URL!")
            return
            
        if not is_valid_url(url):
            messagebox.showerror("Error", "Invalid URL! Please include http:// or https://")
            return
            
        # Clear previous results
        self.clear_results()
        
        # Disable scrape button
        self.scrape_button.configure(state="disabled", text="⏳ Scraping...")
        self.update_status("⏳ Scraping in progress...")
        
        # Start scraping in thread
        thread = threading.Thread(target=self.scrape_website, args=(url,))
        thread.daemon = True
        thread.start()
        
    def scrape_website(self, url):
        """Scrape website in background"""
        try:
            # Detect website type
            website_type = detect_website_type(url)
            
            # Show starting message
            self.results_text.insert("end", f"🌐 SCRAPING WEBSITE\n", "title")
            self.results_text.insert("end", "=" * 50 + "\n\n", "info")
            self.results_text.insert("end", f"📍 URL: {url}\n", "info")
            self.results_text.insert("end", f"🏷️  Type: {website_type}\n\n", "info")
            self.results_text.see("end")
            
            # Scrape
            data = scrape_website(url)
            
            if not data:
                self.results_text.insert("end", "❌ SCRAPING FAILED\n", "error")
                self.results_text.insert("end", "\nPossible reasons:\n", "error")
                self.results_text.insert("end", "• Website is down or unreachable\n", "error")
                self.results_text.insert("end", "• URL is incorrect\n", "error")
                self.results_text.insert("end", "• Website blocked the request\n", "error")
                self.results_text.insert("end", "• Network connection issue\n", "error")
                self.status_label.configure(text="❌ Failed")
                self.update_status("❌ Scraping failed")
                return
            
            # Store data
            self.scraped_data = data
            
            # Display statistics
            self.display_scraped_data(data, website_type)
            
            # Export data
            self.export_data(data)
            
        except Exception as e:
            self.results_text.insert("end", f"\n❌ ERROR: {str(e)}\n", "error")
            self.status_label.configure(text="❌ Error")
            self.update_status(f"❌ Error: {str(e)}")
        finally:
            # Re-enable scrape button
            self.window.after(0, lambda: self.scrape_button.configure(state="normal", text="🚀 Scrape"))
            
    def display_scraped_data(self, data, website_type):
        """Display scraped data in results"""
        stats = data.get('statistics', {})
        
        # Statistics
        self.results_text.insert("end", "📊 STATISTICS\n", "title")
        self.results_text.insert("end", "-" * 40 + "\n", "info")
        self.results_text.insert("end", f"🏷️ Website Type: {website_type}\n", "info")
        self.results_text.insert("end", f"📑 Headings: {stats.get('total_headings', 0)}\n", "info")
        self.results_text.insert("end", f"📝 Paragraphs: {stats.get('total_paragraphs', 0)}\n", "info")
        self.results_text.insert("end", f"🖼️ Images: {stats.get('total_images', 0)}\n", "info")
        self.results_text.insert("end", f"🔗 Links: {stats.get('total_links', 0)}\n\n", "info")
        
        # Title
        self.results_text.insert("end", "📄 TITLE\n", "title")
        self.results_text.insert("end", "-" * 40 + "\n", "info")
        self.results_text.insert("end", f"{data['title']}\n\n", "info")
        
        # Headings
        if data['headings']:
            self.results_text.insert("end", "📑 HEADINGS\n", "title")
            self.results_text.insert("end", "-" * 40 + "\n", "info")
            for i, heading in enumerate(data['headings'][:10], 1):
                self.results_text.insert("end", f"{i}. {heading}\n", "heading")
            if len(data['headings']) > 10:
                self.results_text.insert("end", f"... and {len(data['headings']) - 10} more\n", "info")
            self.results_text.insert("end", "\n")
        
        # Paragraphs (first 3)
        if data['paragraphs']:
            self.results_text.insert("end", "📝 PARAGRAPHS (Sample)\n", "title")
            self.results_text.insert("end", "-" * 40 + "\n", "info")
            for i, para in enumerate(data['paragraphs'][:3], 1):
                self.results_text.insert("end", f"{para[:200]}...\n\n", "info")
            if len(data['paragraphs']) > 3:
                self.results_text.insert("end", f"... and {len(data['paragraphs']) - 3} more\n\n", "info")
        
        # Images (first 5)
        if data['images']:
            self.results_text.insert("end", "🖼️  IMAGES\n", "title")
            self.results_text.insert("end", "-" * 40 + "\n", "info")
            for i, img in enumerate(data['images'][:5], 1):
                self.results_text.insert("end", f"{i}. {img[:80]}...\n", "info")
            if len(data['images']) > 5:
                self.results_text.insert("end", f"... and {len(data['images']) - 5} more\n", "info")
            self.results_text.insert("end", "\n")
        
        # Links (first 5)
        if data['links']:
            self.results_text.insert("end", "🔗 LINKS\n", "title")
            self.results_text.insert("end", "-" * 40 + "\n", "info")
            for i, link in enumerate(data['links'][:5], 1):
                self.results_text.insert("end", f"{i}. {link[:80]}...\n", "link")
            if len(data['links']) > 5:
                self.results_text.insert("end", f"... and {len(data['links']) - 5} more\n", "info")
            self.results_text.insert("end", "\n")
        
        # Success message
        self.results_text.insert("end", "✅ DATA EXTRACTED SUCCESSFULLY!\n", "success")
        self.results_text.insert("end", "=" * 50 + "\n", "info")
        
        self.status_label.configure(text="✅ Scraping Complete")
        self.update_status("✅ Scraping completed successfully")
        
    def export_data(self, data):
        """Export data to CSV and/or JSON"""
        if not data:
            return
            
        exports = []
        
        if self.export_csv_var.get():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_file = f"outputs/scraped_data_{timestamp}.csv"
            if export_to_csv(data, csv_file):
                exports.append("CSV")
                
        if self.export_json_var.get():
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            json_file = f"outputs/scraped_data_{timestamp}.json"
            if export_to_json(data, json_file):
                exports.append("JSON")
        
        if exports:
            self.results_text.insert("end", f"\n💾 Exported to: {', '.join(exports)}\n", "success")
            self.results_text.insert("end", f"📁 Check 'outputs' folder\n", "info")
            
            # Add open folder button
            open_folder_btn = ctk.CTkButton(
                self.main_container,
                text="📂 Open Output Folder",
                width=150,
                height=30,
                font=ctk.CTkFont(size=12),
                command=self.open_output_folder
            )
            open_folder_btn.pack(pady=(0, 10))
            
    def open_output_folder(self):
        """Open the outputs folder"""
        if os.path.exists('outputs'):
            if os.name == 'nt':  # Windows
                os.startfile('outputs')
            else:  # Mac/Linux
                import subprocess
                subprocess.Popen(['open', 'outputs'] if os.name == 'posix' else ['xdg-open', 'outputs'])
        else:
            messagebox.showinfo("Info", "Outputs folder doesn't exist yet.")
            
    def run(self):
        """Run the GUI application"""
        self.window.mainloop()

def main():
    """Main function"""
    # Create outputs folder if it doesn't exist
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
    
    # Run GUI
    app = WebScraperGUI()
    app.run()

if __name__ == "__main__":
    main()