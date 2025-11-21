"""Browser automation driver with anti-detection features."""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from typing import Optional, Any
import time

from src.config_manager import ConfigManager
from src.logger_service import LoggerService


class BrowserDriver:
    """Manages Selenium WebDriver with anti-detection configuration."""
    
    def __init__(self, config: ConfigManager, logger: LoggerService):
        """Initialize BrowserDriver.
        
        Args:
            config: Configuration manager instance
            logger: Logger service instance
        """
        self.config = config
        self.logger = logger
        self.driver: Optional[webdriver.Chrome] = None
    
    def initialize(self) -> webdriver.Chrome:
        """Initialize Chrome WebDriver with anti-detection settings.
        
        Returns:
            Configured Chrome WebDriver instance
        """
        self.logger.info("Initializing Chrome WebDriver", "BrowserDriver")
        
        options = Options()
        
        # Add configured options
        for option in self.config.get_browser_options():
            options.add_argument(option)
        
        # Additional anti-detection settings
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Disable images for faster loading (optional)
        # prefs = {"profile.managed_default_content_settings.images": 2}
        # options.add_experimental_option("prefs", prefs)
        
        try:
            self.driver = webdriver.Chrome(options=options)
            
            # Remove navigator.webdriver property
            self.driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
                'source': '''
                    Object.defineProperty(navigator, 'webdriver', {
                        get: () => undefined
                    })
                '''
            })
            
            # Set page load timeout
            timeout = self.config.get('scraping.page_load_timeout', 30)
            self.driver.set_page_load_timeout(timeout)
            
            self.logger.info("Chrome WebDriver initialized successfully", "BrowserDriver")
            return self.driver
            
        except WebDriverException as e:
            self.logger.error(f"Failed to initialize WebDriver: {e}", "BrowserDriver", exc_info=True)
            raise
    
    def navigate_to(self, url: str) -> None:
        """Navigate to specified URL.
        
        Args:
            url: Target URL
        """
        if not self.driver:
            raise RuntimeError("WebDriver not initialized. Call initialize() first.")
        
        self.logger.info(f"Navigating to: {url}", "BrowserDriver")
        try:
            self.driver.get(url)
            time.sleep(2)  # Wait for page to stabilize
            
            # Check for login wall
            self._handle_login_wall()
            
        except TimeoutException:
            self.logger.warning(f"Page load timeout for {url}", "BrowserDriver")
        except WebDriverException as e:
            self.logger.error(f"Navigation failed: {e}", "BrowserDriver")
            raise
    
    def _handle_login_wall(self) -> None:
        """Detect and handle login modal/overlay."""
        try:
            # Common login modal selectors for Tokopedia
            login_selectors = [
                "button[data-testid='btnCloseModal']",
                ".css-1y7oint",  # Close button
                "[aria-label='close']"
            ]
            
            for selector in login_selectors:
                try:
                    close_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if close_button.is_displayed():
                        self.logger.warning("Login modal detected, attempting to close", "BrowserDriver")
                        close_button.click()
                        time.sleep(1)
                        return
                except:
                    continue
                    
        except Exception as e:
            # If we can't close the modal, just log and continue
            self.logger.debug(f"No login modal detected or unable to close: {e}", "BrowserDriver")
    
    def wait_for_element(self, selector: str, by: By = By.CSS_SELECTOR, timeout: int = 10) -> Any:
        """Wait for element to be present.
        
        Args:
            selector: Element selector
            by: Selenium By locator strategy
            timeout: Maximum wait time in seconds
            
        Returns:
            WebElement if found
            
        Raises:
            TimeoutException: If element not found within timeout
        """
        if not self.driver:
            raise RuntimeError("WebDriver not initialized")
        
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, selector))
            )
            return element
        except TimeoutException:
            self.logger.warning(f"Element not found: {selector}", "BrowserDriver")
            raise
    
    def execute_script(self, script: str, *args) -> Any:
        """Execute JavaScript in the browser.
        
        Args:
            script: JavaScript code to execute
            *args: Arguments to pass to the script
            
        Returns:
            Script execution result
        """
        if not self.driver:
            raise RuntimeError("WebDriver not initialized")
        
        return self.driver.execute_script(script, *args)
    
    def quit(self) -> None:
        """Close browser and cleanup resources."""
        if self.driver:
            self.logger.info("Closing browser", "BrowserDriver")
            try:
                self.driver.quit()
            except Exception as e:
                self.logger.error(f"Error closing browser: {e}", "BrowserDriver")
            finally:
                self.driver = None
