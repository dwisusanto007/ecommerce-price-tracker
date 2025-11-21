"""Pagination and lazy loading handler."""

import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from typing import Optional

from src.browser_driver import BrowserDriver
from src.config_manager import ConfigManager
from src.logger_service import LoggerService


class PaginationHandler:
    """Handles lazy loading via scrolling and page navigation."""
    
    def __init__(self, driver: BrowserDriver, config: ConfigManager, logger: LoggerService):
        """Initialize PaginationHandler.
        
        Args:
            driver: Browser driver instance
            config: Configuration manager
            logger: Logger service
        """
        self.driver = driver
        self.config = config
        self.logger = logger
        self.current_page = 1
    
    def scroll_to_load_all(self) -> None:
        """Scroll down incrementally to load all products via lazy loading."""
        if not self.driver.driver:
            raise RuntimeError("WebDriver not initialized")
        
        self.logger.info("Starting incremental scroll to load products", "PaginationHandler")
        
        scroll_delay = self.config.get_scroll_delay()
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        scroll_attempts = 0
        max_attempts = 50  # Prevent infinite loops
        
        while scroll_attempts < max_attempts:
            # Scroll down by viewport height
            self.driver.execute_script("window.scrollBy(0, window.innerHeight);")
            
            # Wait for content to load
            time.sleep(scroll_delay)
            
            # Calculate new scroll height
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            
            # Check if we've reached the bottom
            current_position = self.driver.execute_script(
                "return window.pageYOffset + window.innerHeight"
            )
            
            if current_position >= new_height - 100:  # Within 100px of bottom
                self.logger.info("Reached page footer", "PaginationHandler")
                break
            
            # Check if new content loaded
            if new_height == last_height:
                scroll_attempts += 1
                if scroll_attempts >= 3:  # No new content after 3 attempts
                    self.logger.info("No new content loading, stopping scroll", "PaginationHandler")
                    break
            else:
                scroll_attempts = 0  # Reset counter if new content loaded
            
            last_height = new_height
        
        # Scroll back to top for easier element access
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
        
        self.logger.info("Scroll complete", "PaginationHandler")
    
    def has_next_page(self) -> bool:
        """Check if there's a next page button.
        
        Returns:
            True if next page exists, False otherwise
        """
        if not self.driver.driver:
            return False
        
        try:
            # Tokopedia next page selectors
            next_selectors = [
                "button[aria-label='Laman berikutnya']",
                "button[data-testid='btnShopProductPageNext']",
                "a[aria-label='Next']",
                ".css-16uzo3v-unf-pagination-item:last-child"
            ]
            
            for selector in next_selectors:
                try:
                    next_button = self.driver.driver.find_element(By.CSS_SELECTOR, selector)
                    if next_button.is_displayed() and next_button.is_enabled():
                        # Check if button is not disabled
                        classes = next_button.get_attribute("class") or ""
                        if "disabled" not in classes.lower():
                            return True
                except NoSuchElementException:
                    continue
            
            return False
            
        except Exception as e:
            self.logger.debug(f"Error checking for next page: {e}", "PaginationHandler")
            return False
    
    def go_to_next_page(self) -> bool:
        """Navigate to the next page.
        
        Returns:
            True if navigation successful, False otherwise
        """
        if not self.driver.driver:
            return False
        
        try:
            # Try clicking next button
            next_selectors = [
                "button[aria-label='Laman berikutnya']",
                "button[data-testid='btnShopProductPageNext']",
                "a[aria-label='Next']"
            ]
            
            for selector in next_selectors:
                try:
                    next_button = self.driver.driver.find_element(By.CSS_SELECTOR, selector)
                    if next_button.is_displayed() and next_button.is_enabled():
                        self.logger.info(f"Navigating to page {self.current_page + 1}", "PaginationHandler")
                        next_button.click()
                        time.sleep(3)  # Wait for page load
                        self.current_page += 1
                        return True
                except NoSuchElementException:
                    continue
            
            # Alternative: Modify URL parameter
            current_url = self.driver.driver.current_url
            if "page=" in current_url:
                new_url = current_url.replace(f"page={self.current_page}", f"page={self.current_page + 1}")
            else:
                separator = "&" if "?" in current_url else "?"
                new_url = f"{current_url}{separator}page={self.current_page + 1}"
            
            self.logger.info(f"Navigating to page {self.current_page + 1} via URL", "PaginationHandler")
            self.driver.navigate_to(new_url)
            self.current_page += 1
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to navigate to next page: {e}", "PaginationHandler")
            return False
    
    def get_current_page_number(self) -> int:
        """Get current page number.
        
        Returns:
            Current page number
        """
        return self.current_page
