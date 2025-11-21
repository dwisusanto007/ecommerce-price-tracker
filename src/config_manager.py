"""Configuration management for the price tracker system."""

import json
import os
from typing import Any, Dict, List, Optional


class ConfigManager:
    """Manages application configuration from files or environment variables."""
    
    DEFAULT_CONFIG = {
        "browser": {
            "headless": False,
            "disable_automation": True,
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        },
        "scraping": {
            "scroll_delay": 2.0,
            "page_load_timeout": 30,
            "retry_attempts": 3,
            "retry_delay": 5
        },
        "output": {
            "directory": "./output",
            "filename_prefix": "tokopedia_products"
        }
    }
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize ConfigManager.
        
        Args:
            config_path: Path to configuration JSON file. If None, uses defaults.
        """
        self.config = self.load_config(config_path)
    
    def load_config(self, config_path: Optional[str] = None) -> Dict[str, Any]:
        """Load configuration from file or use defaults.
        
        Args:
            config_path: Path to configuration JSON file
            
        Returns:
            Configuration dictionary
        """
        config = self.DEFAULT_CONFIG.copy()
        
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                    # Deep merge user config with defaults
                    config = self._deep_merge(config, user_config)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Failed to load config from {config_path}: {e}")
                print("Using default configuration")
        
        return config
    
    def _deep_merge(self, base: Dict, override: Dict) -> Dict:
        """Deep merge two dictionaries.
        
        Args:
            base: Base dictionary
            override: Dictionary with values to override
            
        Returns:
            Merged dictionary
        """
        result = base.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        return result
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by dot-notation key.
        
        Args:
            key: Configuration key in dot notation (e.g., 'browser.headless')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def get_browser_options(self) -> List[str]:
        """Get browser options for Selenium WebDriver.
        
        Returns:
            List of Chrome options
        """
        options = []
        
        if self.get('browser.headless', False):
            options.append('--headless')
        
        if self.get('browser.disable_automation', True):
            options.append('--disable-blink-features=AutomationControlled')
        
        user_agent = self.get('browser.user_agent')
        if user_agent:
            options.append(f'user-agent={user_agent}')
        
        # Additional anti-detection options
        options.extend([
            '--no-sandbox',
            '--disable-dev-shm-usage',
            '--disable-gpu',
            '--window-size=1920,1080'
        ])
        
        return options
    
    def get_scroll_delay(self) -> float:
        """Get scroll delay in seconds.
        
        Returns:
            Scroll delay as float
        """
        return float(self.get('scraping.scroll_delay', 2.0))
    
    def get_output_path(self) -> str:
        """Get output directory path.
        
        Returns:
            Output directory path
        """
        return self.get('output.directory', './output')
