"""Main scraper engine that orchestrates the scraping process."""

from typing import List
from urllib.parse import quote

from src.config_manager import ConfigManager
from src.logger_service import LoggerService
from src.browser_driver import BrowserDriver
from src.pagination_handler import PaginationHandler
from src.data_extractor import DataExtractor
from src.data_exporter import DataExporter
from src.models import ProductData
from src.error_handler import retry_with_backoff


class ScraperEngine:
    """Orchestrates the entire scraping workflow."""
    
    def __init__(self, config: ConfigManager, logger: LoggerService):
        """Initialize ScraperEngine.
        
        Args:
            config: Configuration manager
            logger: Logger service
        """
        self.config = config
        self.logger = logger
        self.driver = BrowserDriver(config, logger)
        self.pagination_handler = None
        self.data_extractor = None
        self.data_exporter = DataExporter(config, logger)
        self.all_products: List[ProductData] = []
    
    def scrape(self, keyword: str, num_pages: int) -> List[ProductData]:
        """Execute full scraping process.
        
        Args:
            keyword: Search keyword
            num_pages: Number of pages to scrape
            
        Returns:
            List of ProductData objects
        """
        try:
            # Initialize browser
            self.logger.info("Starting scraping process", "ScraperEngine")
            self.driver.initialize()
            
            # Initialize handlers
            self.pagination_handler = PaginationHandler(self.driver, self.config, self.logger)
            self.data_extractor = DataExtractor(self.driver, self.logger)
            
            # Build search URL
            search_url = self._build_search_url(keyword)
            self.logger.info(f"Search URL: {search_url}", "ScraperEngine")
            
            # Navigate to search page
            self.driver.navigate_to(search_url)
            
            # Scrape pages
            pages_scraped = 0
            while pages_scraped < num_pages:
                self.logger.info(f"Scraping page {pages_scraped + 1}/{num_pages}", "ScraperEngine")
                
                # Scrape current page
                products = self.scrape_page()
                self.all_products.extend(products)
                
                pages_scraped += 1
                
                # Check if we need to go to next page
                if pages_scraped < num_pages:
                    if self.pagination_handler.has_next_page():
                        if not self.pagination_handler.go_to_next_page():
                            self.logger.warning("Failed to navigate to next page, stopping", "ScraperEngine")
                            break
                    else:
                        self.logger.info("No more pages available", "ScraperEngine")
                        break
            
            self.logger.info(f"Scraping complete. Total products: {len(self.all_products)}", "ScraperEngine")
            return self.all_products
            
        except Exception as e:
            self.logger.error(f"Scraping failed: {e}", "ScraperEngine", exc_info=True)
            self.handle_error(e)
            return self.all_products
            
        finally:
            # Cleanup
            self.driver.quit()
    
    @retry_with_backoff(max_attempts=3, base_delay=2.0)
    def scrape_page(self) -> List[ProductData]:
        """Scrape products from current page.
        
        Returns:
            List of ProductData from current page
        """
        products = []
        
        try:
            # Scroll to load all products
            self.pagination_handler.scroll_to_load_all()
            
            # Find product containers
            containers = self.data_extractor.find_product_containers()
            self.logger.info(f"Found {len(containers)} product containers", "ScraperEngine")
            
            # Extract data from each container
            for idx, container in enumerate(containers, 1):
                try:
                    product = self.data_extractor.extract_product_data(container)
                    if product:
                        products.append(product)
                        self.logger.debug(f"Extracted product {idx}: {product.product_name[:50]}", "ScraperEngine")
                except Exception as e:
                    self.logger.warning(f"Failed to extract product {idx}: {e}", "ScraperEngine")
                    continue
            
            self.logger.info(f"Successfully extracted {len(products)} products from page", "ScraperEngine")
            return products
            
        except Exception as e:
            self.logger.error(f"Page scraping failed: {e}", "ScraperEngine")
            raise
    
    def handle_error(self, error: Exception) -> None:
        """Handle errors and save partial data.
        
        Args:
            error: Exception that occurred
        """
        self.logger.error(f"Handling error: {error}", "ScraperEngine")
        
        # Save partial data if available
        if self.all_products:
            self.logger.info(f"Saving {len(self.all_products)} products before termination", "ScraperEngine")
            try:
                excel_path = self.data_exporter.export_to_excel(self.all_products)
                csv_path = self.data_exporter.export_to_csv(self.all_products)
                self.logger.info(f"Partial data saved to: {excel_path}", "ScraperEngine")
            except Exception as e:
                self.logger.error(f"Failed to save partial data: {e}", "ScraperEngine")
    
    def _build_search_url(self, keyword: str) -> str:
        """Build Tokopedia search URL from keyword.
        
        Args:
            keyword: Search keyword
            
        Returns:
            Complete search URL
        """
        encoded_keyword = quote(keyword)
        return f"https://www.tokopedia.com/search?q={encoded_keyword}"
