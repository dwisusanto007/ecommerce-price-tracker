"""Input validation functions."""

import re
from typing import Tuple


def validate_keyword(keyword: str) -> Tuple[bool, str]:
    """Validate search keyword input.
    
    Args:
        keyword: Search keyword string
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not keyword or not isinstance(keyword, str):
        return False, "Keyword cannot be empty"
    
    if not keyword.strip():
        return False, "Keyword cannot be only whitespace"
    
    return True, ""


def validate_page_count(page_count_str: str) -> Tuple[bool, str, int]:
    """Validate page count input.
    
    Args:
        page_count_str: Page count as string
        
    Returns:
        Tuple of (is_valid, error_message, page_count_int)
    """
    try:
        page_count = int(page_count_str)
        
        if page_count <= 0:
            return False, "Page count must be a positive integer", 0
        
        if page_count > 50:
            return False, "Page count cannot exceed 50 (to avoid excessive scraping)", 0
        
        return True, "", page_count
        
    except ValueError:
        return False, "Page count must be a valid integer", 0


def validate_url(url: str) -> Tuple[bool, str]:
    """Validate store URL input.
    
    Args:
        url: Store URL string
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not url or not isinstance(url, str):
        return False, "URL cannot be empty"
    
    # Basic URL validation
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    if not url_pattern.match(url):
        return False, "Invalid URL format"
    
    # Check if it's a Tokopedia URL
    if 'tokopedia.com' not in url.lower():
        return False, "URL must be from tokopedia.com"
    
    return True, ""
