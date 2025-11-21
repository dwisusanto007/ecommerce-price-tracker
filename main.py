"""Main entry point for E-Commerce Price Tracker."""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config_manager import ConfigManager
from src.logger_service import LoggerService
from src.scraper_engine import ScraperEngine
from src.data_exporter import DataExporter
from src.input_validator import validate_keyword, validate_page_count


def print_banner():
    """Print application banner."""
    print("=" * 60)
    print("  E-COMMERCE PRICE TRACKER")
    print("  Tokopedia Product Scraper")
    print("=" * 60)
    print()


def get_user_input():
    """Get and validate user input.
    
    Returns:
        Tuple of (keyword, num_pages) or None if validation fails
    """
    # Get search keyword
    print("Enter search keyword (e.g., 'laptop gaming asus'):")
    keyword = input("> ").strip()
    
    is_valid, error_msg = validate_keyword(keyword)
    if not is_valid:
        print(f"❌ Error: {error_msg}")
        return None
    
    # Get number of pages
    print("\nHow many pages to scrape? (1-50):")
    page_count_str = input("> ").strip()
    
    is_valid, error_msg, num_pages = validate_page_count(page_count_str)
    if not is_valid:
        print(f"❌ Error: {error_msg}")
        return None
    
    return keyword, num_pages


def main():
    """Main application entry point."""
    print_banner()
    
    # Initialize components
    config = ConfigManager()
    logger = LoggerService()
    
    logger.info("Application started", "Main")
    
    try:
        # Get user input
        user_input = get_user_input()
        if not user_input:
            print("\n❌ Invalid input. Exiting.")
            return 1
        
        keyword, num_pages = user_input
        
        print(f"\n🔍 Searching for: '{keyword}'")
        print(f"📄 Pages to scrape: {num_pages}")
        print(f"\n⏳ Starting scraper... (This may take a few minutes)")
        print()
        
        # Initialize and run scraper
        scraper = ScraperEngine(config, logger)
        products = scraper.scrape(keyword, num_pages)
        
        if not products:
            print("\n⚠️  No products found. Please try a different keyword.")
            logger.warning("No products extracted", "Main")
            return 1
        
        print(f"\n✅ Successfully scraped {len(products)} products!")
        
        # Export data
        print("\n📊 Exporting data...")
        exporter = DataExporter(config, logger)
        
        excel_path = exporter.export_to_excel(products)
        csv_path = exporter.export_to_csv(products)
        
        print(f"\n✅ Data exported successfully!")
        print(f"   📁 Excel: {excel_path}")
        print(f"   📁 CSV: {csv_path}")
        
        # Show summary
        print(f"\n📈 Summary:")
        print(f"   Total products: {len(products)}")
        
        if products:
            prices = [p.price for p in products if p.price > 0]
            if prices:
                print(f"   Price range: Rp {min(prices):,} - Rp {max(prices):,}")
                print(f"   Average price: Rp {sum(prices) // len(prices):,}")
        
        print(f"\n🎉 Scraping complete! Check the output folder for results.")
        logger.info("Application completed successfully", "Main")
        return 0
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Scraping interrupted by user.")
        logger.warning("Application interrupted by user", "Main")
        return 1
        
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        logger.error(f"Application error: {e}", "Main", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
