"""Data extraction from HTML elements with fallback mechanisms."""

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from typing import List, Optional
import re

from src.browser_driver import BrowserDriver
from src.logger_service import LoggerService
from src.models import ProductData
from src.price_cleaner import PriceCleaner


# Selector configuration with fallback chains
# Priority: data-testid > semantic tags > structural relationships > XPath
SELECTORS = {
    "product_container": [
        "[data-testid='divProductWrapper']",
        "[data-testid='master-product-card']",
        "div[class*='prd_container']",
        "div[class*='product-card']",
        ".css-bk6tzz",  # Common Tokopedia product card class
        "//div[contains(@class, 'css-') and .//img and .//span[contains(text(), 'Rp')]]"
    ],
    "product_name": [
        "[data-testid='spnProductName']",
        "[data-testid='linkProductName']",
        "span[class*='prd_link-product-name']",
        ".css-3um8ox",
        "//span[not(contains(text(), 'Rp'))]"
    ],
    "price": [
        "[data-testid='spnProductPrice']",
        "[data-testid='linkProductPrice']",
        "span[class*='prd_link-product-price']",
        "div[class*='price']",
        ".css-h66vau",
        "//span[contains(text(), 'Rp')]"
    ],
    "rating": [
        "[data-testid='spnProductRating']",
        "span[class*='rating']",
        ".css-t70v7i",
        "//span[contains(@class, 'rating')]"
    ],
    "sold_count": [
        "[data-testid='spnProductSold']",
        "span[class*='sold']",
        ".css-1kdc32b",
        "//span[contains(text(), 'terjual') or contains(text(), 'Terjual')]"
    ],
    "store_location": [
        "[data-testid='spnShopLoc']",
        "span[class*='location']",
        ".css-1kdc32b",
        "//span[contains(@class, 'location')]"
    ],
    "store_name": [
        "[data-testid='spnShopName']",
        "[data-testid='linkShopName']",
        "span[class*='shop-name']",
        ".css-1kr22w3",
        "//span[contains(@class, 'shop')]"
    ],
    "product_link": [
        "a[data-testid='linkProductName']",
        "a[class*='product']",
        ".css-54k5sq",
        "//a[contains(@href, '/p/')]"
    ]
}


class DataExtractor:
    """Extracts product information from HTML elements."""
    
    def __init__(self, driver: BrowserDriver, logger: LoggerService):
        """Initialize DataExtractor.
        
        Args:
            driver: Browser driver instance
            logger: Logger service
        """
        self.driver = driver
        self.logger = logger
    
    def find_product_containers(self) -> List:
        """Find all product container elements on the page.
        
        Returns:
            List of WebElements containing product data
        """
        if not self.driver.driver:
            raise RuntimeError("WebDriver not initialized")
        
        containers = []
        
        for selector in SELECTORS["product_container"]:
            try:
                if selector.startswith("//"):
                    # XPath selector
                    elements = self.driver.driver.find_elements(By.XPATH, selector)
                else:
                    # CSS selector
                    elements = self.driver.driver.find_elements(By.CSS_SELECTOR, selector)
                
                if elements:
                    self.logger.info(f"Found {len(elements)} products using selector: {selector[:50]}", "DataExtractor")
                    return elements
            except Exception as e:
                self.logger.debug(f"Selector failed: {selector[:50]} - {e}", "DataExtractor")
                continue
        
        self.logger.warning("No product containers found with any selector", "DataExtractor")
        return containers
    
    def extract_product_data(self, container) -> Optional[ProductData]:
        """Extract all product information from a container element.
        
        Args:
            container: WebElement containing product data
            
        Returns:
            ProductData object or None if extraction fails
        """
        try:
            # Extract product name
            product_name = self.extract_with_fallback(container, SELECTORS["product_name"])
            if not product_name:
                self.logger.debug("Product name not found, skipping", "DataExtractor")
                return None
            
            # Extract price
            price_str = self.extract_with_fallback(container, SELECTORS["price"])
            price = PriceCleaner.clean_price(price_str) if price_str else 0
            
            # Extract rating
            rating_str = self.extract_with_fallback(container, SELECTORS["rating"])
            rating = self._parse_rating(rating_str)
            
            # Extract sold count
            sold_count = self.extract_with_fallback(container, SELECTORS["sold_count"]) or ""
            
            # Extract store location
            store_location = self.extract_with_fallback(container, SELECTORS["store_location"]) or ""
            
            # Extract store name
            store_name = self.extract_with_fallback(container, SELECTORS["store_name"]) or ""
            
            # Extract product URL
            product_url = self._extract_product_url(container)
            
            return ProductData(
                marketplace="Tokopedia",
                product_name=product_name.strip(),
                price=price,
                rating=rating,
                sold_count=sold_count.strip(),
                store_location=store_location.strip(),
                store_name=store_name.strip(),
                product_url=product_url
            )
            
        except Exception as e:
            self.logger.warning(f"Failed to extract product data: {e}", "DataExtractor")
            return None
    
    def extract_with_fallback(self, container, selectors: List[str]) -> Optional[str]:
        """Try multiple selectors with fallback mechanism.
        
        Args:
            container: WebElement to search within
            selectors: List of selectors to try in order
            
        Returns:
            Extracted text or None if all selectors fail
        """
        for selector in selectors:
            try:
                if selector.startswith("//"):
                    # XPath selector
                    element = container.find_element(By.XPATH, "." + selector)
                else:
                    # CSS selector
                    element = container.find_element(By.CSS_SELECTOR, selector)
                
                text = element.text.strip()
                if text:
                    return text
            except NoSuchElementException:
                continue
            except Exception as e:
                self.logger.debug(f"Selector error: {selector[:30]} - {e}", "DataExtractor")
                continue
        
        return None
    
    def _extract_product_url(self, container) -> str:
        """Extract product URL from container.
        
        Args:
            container: WebElement containing product
            
        Returns:
            Product URL or empty string
        """
        for selector in SELECTORS["product_link"]:
            try:
                if selector.startswith("//"):
                    link = container.find_element(By.XPATH, "." + selector)
                else:
                    link = container.find_element(By.CSS_SELECTOR, selector)
                
                href = link.get_attribute("href")
                if href:
                    return href
            except:
                continue
        
        return ""
    
    def _parse_rating(self, rating_str: Optional[str]) -> Optional[float]:
        """Parse rating string to float.
        
        Args:
            rating_str: Rating string (e.g., "4.8", "4,8")
            
        Returns:
            Rating as float or None
        """
        if not rating_str:
            return None
        
        try:
            # Extract numeric part
            rating_str = rating_str.replace(",", ".")
            match = re.search(r'(\d+\.?\d*)', rating_str)
            if match:
                return float(match.group(1))
        except (ValueError, AttributeError):
            pass
        
        return None
