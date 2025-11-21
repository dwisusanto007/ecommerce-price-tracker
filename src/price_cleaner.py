"""Price cleaning utilities for Indonesian price strings."""

import re
from typing import Optional


class PriceCleaner:
    """Converts Indonesian price strings to integer values."""
    
    @staticmethod
    def clean_price(price_str: str) -> int:
        """Clean and convert Indonesian price string to integer.
        
        Handles:
        - "Rp" prefix removal
        - Thousand separators (dots)
        - Abbreviations: "jt" (juta/million), "rb" (ribu/thousand)
        
        Args:
            price_str: Indonesian price string (e.g., "Rp 1.500.000", "Rp 1.5jt")
            
        Returns:
            Integer price value, or 0 if parsing fails
            
        Examples:
            >>> PriceCleaner.clean_price("Rp 1.500.000")
            1500000
            >>> PriceCleaner.clean_price("Rp 1.5jt")
            1500000
            >>> PriceCleaner.clean_price("Rp 250rb")
            250000
        """
        if not price_str or not isinstance(price_str, str):
            return 0
        
        try:
            # Remove "Rp" prefix and whitespace
            cleaned = price_str.replace("Rp", "").replace(" ", "").strip()
            
            # Handle abbreviations
            if "jt" in cleaned.lower():
                return PriceCleaner.parse_abbreviation(cleaned, "jt")
            elif "rb" in cleaned.lower():
                return PriceCleaner.parse_abbreviation(cleaned, "rb")
            
            # Remove thousand separators (dots)
            cleaned = cleaned.replace(".", "")
            
            # Remove any remaining non-digit characters except decimal point
            cleaned = re.sub(r'[^\d,]', '', cleaned)
            
            # Handle decimal comma (Indonesian format)
            if "," in cleaned:
                cleaned = cleaned.replace(",", "")
            
            # Convert to integer
            if cleaned:
                return int(cleaned)
            else:
                return 0
                
        except (ValueError, AttributeError):
            return 0
    
    @staticmethod
    def parse_abbreviation(value: str, unit: str) -> int:
        """Parse price with abbreviation (jt/rb).
        
        Args:
            value: Price string with abbreviation
            unit: Abbreviation unit ("jt" or "rb")
            
        Returns:
            Integer price value
        """
        try:
            # Extract numeric part
            numeric_part = re.sub(r'[^\d,.]', '', value)
            
            # Replace comma with dot for float conversion
            numeric_part = numeric_part.replace(",", ".")
            
            # Remove extra dots (keep only first one)
            parts = numeric_part.split(".")
            if len(parts) > 2:
                numeric_part = parts[0] + "." + "".join(parts[1:])
            
            # Convert to float
            number = float(numeric_part) if numeric_part else 0
            
            # Apply multiplier
            if unit.lower() == "jt":
                return int(number * 1_000_000)
            elif unit.lower() == "rb":
                return int(number * 1_000)
            else:
                return int(number)
                
        except (ValueError, AttributeError):
            return 0
