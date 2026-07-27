"""
run.py - Simple launcher for the Web Scraper
Choose between GUI and Terminal versions
"""

import os
import sys

def main():
    print("=" * 50)
    print("     UNIVERSAL WEB SCRAPER")
    print("=" * 50)
    print("\nHow would you like to run the scraper?")
    print("  [1] GUI (Recommended - Beautiful interface)")
    print("  [2] Terminal (Command line interface)")
    print("  [0] Exit")
    
    choice = input("\nEnter your choice: ").strip()
    
    if choice == '1':
        try:
            # Run GUI version
            from app_gui import main
            main()
        except ImportError as e:
            print(f"\n❌ Error: {e}")
            print("Make sure you have installed customtkinter:")
            print("pip install customtkinter pillow")
            input("\nPress Enter to continue...")
            
    elif choice == '2':
        # Run terminal version
        from app import main
        main()
        
    elif choice == '0':
        print("\n👋 Goodbye!")
        
    else:
        print("\n❌ Invalid choice!")
        input("Press Enter to continue...")

if __name__ == "__main__":
    main()