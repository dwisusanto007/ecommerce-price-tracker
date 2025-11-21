"""Data models for the price tracker system."""

from dataclasses import dataclass, asdict, field
from typing import Optional, Dict, Any


@dataclass
class ProductData:
    """Product information extracted from marketplace."""
    
    marketplace: str
    product_name: str
    price: int
    rating: Optional[float] = None
    sold_count: str = ""
    store_location: str = ""
    store_name: str = ""
    product_url: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert ProductData to dictionary for DataFrame creation.
        
        Returns:
            Dictionary representation of product data
        """
        return asdict(self)


@dataclass
class ScraperConfig:
    """Configuration for scraper behavior."""
    
    headless: bool = False
    scroll_delay: float = 2.0
    page_load_timeout: int = 30
    retry_attempts: int = 3
    retry_delay: int = 5
    output_directory: str = "./output"
    
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]) -> 'ScraperConfig':
        """Create ScraperConfig from dictionary.
        
        Args:
            config_dict: Configuration dictionary
            
        Returns:
            ScraperConfig instance
        """
        return cls(
            headless=config_dict.get('headless', False),
            scroll_delay=config_dict.get('scroll_delay', 2.0),
            page_load_timeout=config_dict.get('page_load_timeout', 30),
            retry_attempts=config_dict.get('retry_attempts', 3),
            retry_delay=config_dict.get('retry_delay', 5),
            output_directory=config_dict.get('output_directory', './output')
        )
